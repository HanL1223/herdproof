"""Digital Earth Australia transport for SatelliteAdapter: open data, no key, CC BY 4.0.

Annual woody cover from DEA Land Cover v2 (level4 band) and ground cover from DEA Fractional Cover Percentiles v4
(100 - median bare soil), read as Cloud-Optimised GeoTIFF windows found through the DEA STAC API.
Docs: https://knowledge.dea.ga.gov.au/guides/setup/gis/stac/
      https://knowledge.dea.ga.gov.au/data/product/dea-land-cover-landsat/
      https://knowledge.dea.ga.gov.au/data/product/dea-fractional-cover-percentiles-landsat/
"""

import importlib.util
import json
from collections import defaultdict
from collections.abc import Callable, Iterator
from pathlib import Path
from typing import Any
from urllib.parse import urlencode

from herdproof.adapters.http import HttpClient
from herdproof.config import settings

STAC_SEARCH = "https://explorer.dea.ga.gov.au/stac/search"
S3_PREFIX, HTTPS_PREFIX = "s3://dea-public-data/", "https://dea-public-data.s3.ap-southeast-2.amazonaws.com/"
LANDCOVER, FRACTIONAL_COVER = "ga_ls_landcover_class_cyear_3", "ga_ls_fc_pc_cyear_3"
# Level 4 classes whose lifeform is woody (cultivated, natural terrestrial, natural aquatic).
WOODY_CLASSES = (2, *range(9, 14), 20, *range(27, 32), 56, *range(63, 78))
WOODY_FROM_YEAR = 2018  # gives a pre-2021 baseline for the 31 Dec 2020 deforestation cut-off
PROVIDER = "Digital Earth Australia (Land Cover v2, Fractional Cover Percentiles v4)"
GDAL_ENV = {"GDAL_DISABLE_READDIR_ON_OPEN": "EMPTY_DIR", "GDAL_HTTP_MAX_RETRY": "5", "GDAL_HTTP_RETRY_DELAY": "2"}

Geometry = dict[str, Any]


class DeaClient:
    """Returns the provider-agnostic satellite payload for one property boundary (GeoJSON, WGS84)."""

    def __init__(self, boundary: Geometry, http: HttpClient | None = None):
        if importlib.util.find_spec("rasterio") is None:
            raise RuntimeError("DEA pulls need the optional extra: uv sync --extra dea")
        self.boundary = boundary
        self.http = http or HttpClient()

    def __call__(self, key: str, operation: str | None = None, **params: Any) -> dict:
        area = area_ha(self.boundary)
        last = settings.as_at.year
        woody = self._annual(LANDCOVER, "level4", WOODY_FROM_YEAR, last, _woody_pct)
        cover = self._annual(
            FRACTIONAL_COVER, "bs_pc_50", settings.period_start.year, settings.period_end.year, _ground_cover
        )
        if not woody or not cover:
            raise RuntimeError("DEA returned no Land Cover or Fractional Cover pixels inside this boundary")
        return {
            "propertyId": key,
            "provider": PROVIDER,
            "boundary": {"areaHa": round(area, 1)},
            # DEA has no biomass product, so TSDM stays null and the stocking check is not assessed.
            "pasture": [{"date": f"{y}-12-31", "tsdmKgHa": None, "groundCoverPct": round(v, 1)} for y, v in cover],
            "woodyCover": [
                {"date": f"{y}-12-31", "areaHa": round(v * area / 100, 1), "pct": round(v, 2)} for y, v in woody
            ],
        }

    def _annual(
        self, collection: str, band: str, first: int, last: int, stat: Callable[[Any], float]
    ) -> list[tuple[int, float]]:
        import numpy as np

        hrefs: dict[int, list[str]] = defaultdict(list)
        for item in self._search(collection, f"{first}-01-01/{last}-12-31"):
            props = item["properties"]
            hrefs[int((props.get("start_datetime") or props["datetime"])[:4])].append(_asset_href(item, band))
        out = []
        for year in sorted(hrefs):
            values = np.concatenate([_pixels(h, self.boundary) for h in hrefs[year]])  # tiles do not overlap
            if values.size:
                out.append((year, stat(values)))
        return out

    def _search(self, collection: str, datetime: str) -> Iterator[dict]:
        query = {
            "collections": collection,
            "bbox": json.dumps(bbox(self.boundary), separators=(",", ":")),
            "datetime": datetime,
            "limit": 100,
        }
        url: str | None = f"{STAC_SEARCH}?{urlencode(query)}"
        while url:
            page = self.http.get_json(url)
            yield from page["features"]
            url = next((link["href"] for link in page.get("links", []) if link.get("rel") == "next"), None)


def _asset_href(item: dict, band: str) -> str:
    if band not in item["assets"]:
        raise RuntimeError(f"{item['id']} has no '{band}' asset; assets are {sorted(item['assets'])}")
    href = item["assets"][band]["href"]
    return HTTPS_PREFIX + href.removeprefix(S3_PREFIX) if href.startswith(S3_PREFIX) else href


def _pixels(href: str, geometry: Geometry) -> Any:
    """Valid pixel values whose centres fall inside the boundary (nodata and outside pixels dropped)."""
    import numpy as np
    import rasterio
    from rasterio.mask import mask
    from rasterio.warp import transform_geom

    with rasterio.Env(**GDAL_ENV), rasterio.open(href) as ds:
        try:
            data, _ = mask(ds, [transform_geom("EPSG:4326", ds.crs, geometry)], crop=True, filled=False, indexes=1)
        except ValueError:  # boundary does not overlap this tile
            return np.empty(0, dtype="uint8")
    return data.compressed()


def _woody_pct(level4: Any) -> float:
    import numpy as np

    return float(np.isin(level4, WOODY_CLASSES).mean() * 100)


def _ground_cover(bare_soil_pct: Any) -> float:
    return float(100 - bare_soil_pct.astype("float64").mean())


def area_ha(geometry: Geometry) -> float:
    """Area in hectares, measured in GDA94 / Australian Albers (EPSG:3577, equal-area)."""
    from rasterio.warp import transform_geom

    g = transform_geom("EPSG:4326", "EPSG:3577", geometry)
    polygons = [g["coordinates"]] if g["type"] == "Polygon" else g["coordinates"]
    return sum(abs(_shoelace(r)) * (1 if i == 0 else -1) for p in polygons for i, r in enumerate(p)) / 10_000


def _shoelace(ring: list) -> float:
    return sum(x0 * y1 - x1 * y0 for (x0, y0, *_), (x1, y1, *_) in zip(ring, ring[1:], strict=False)) / 2


def bbox(geometry: Geometry) -> list[float]:
    polygons = [geometry["coordinates"]] if geometry["type"] == "Polygon" else geometry["coordinates"]
    xs, ys = zip(*(pt[:2] for p in polygons for ring in p for pt in ring), strict=True)
    return [min(xs), min(ys), max(xs), max(ys)]


def load_boundary(path: Path | None = None, bbox_text: str | None = None) -> Geometry:
    """Boundary from a GeoJSON file (geometry, Feature or FeatureCollection) or 'min_lon,min_lat,max_lon,max_lat'."""
    if bbox_text:
        x0, y0, x1, y1 = (float(v) for v in bbox_text.split(","))
        geometry: Geometry = {"type": "Polygon", "coordinates": [[[x0, y0], [x1, y0], [x1, y1], [x0, y1], [x0, y0]]]}
    elif path:
        obj = json.loads(Path(path).read_text(encoding="utf-8-sig"))
        features = obj["features"] if obj["type"] == "FeatureCollection" else [obj]
        parts = [c for f in features for c in _polygons(f.get("geometry", f))]
        geometry = {"type": "MultiPolygon", "coordinates": parts}
    else:
        raise ValueError("Give a GeoJSON boundary file or a bbox")
    x0, y0, x1, y1 = bbox(geometry)
    if not (112 <= x0 <= x1 <= 154 and -44 <= y0 <= y1 <= -9):
        raise ValueError("Boundary must be longitude, latitude (WGS84) inside Australia")
    return geometry


def _polygons(g: Geometry) -> list:
    if g["type"] == "Polygon":
        return [g["coordinates"]]
    if g["type"] == "MultiPolygon":
        return g["coordinates"]
    raise ValueError(f"Boundary must be Polygon or MultiPolygon, got {g['type']}")
