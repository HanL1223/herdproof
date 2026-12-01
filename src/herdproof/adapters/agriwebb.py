"""AgriWebb GraphQL adapter (https://api.agriwebb.com/v2). Marketplace partners authenticate via OAuth2.

Schema per https://docs.agriwebb.com/graphql/queries/fields and /animals-with-count (checked Dec 2026).
"""

import os
from typing import Any

from herdproof.adapters.base import FarmRef, Rows, SourceAdapter, ms_to_date
from herdproof.adapters.http import HttpClient

API_URL = "https://api.agriwebb.com/v2"  # staging: https://api.staging.agriwebb.com/v2

FIELDS_QUERY = """
query Fields($farmId: String!) {
  fields(filter: { farmId: { _eq: $farmId } }) { id name totalArea grazableArea unit landUse }
}"""

ANIMALS_QUERY = """
query Animals($farmId: String!, $limit: Int, $skip: Int) {
  animalsWithCount(farmId: $farmId, limit: $limit, skip: $skip) {
    nonPagedCount
    animals {
      animalId
      identity { eid vid tags { type vid state } }
      characteristics { birthDate sex breedAssessed speciesCommonName }
      state { fate onFarm onFarmDate offFarmDate fertilityStatus }
      purchaseLocationId
      records {
        recordId recordType observationDate
        ... on WeighRecord { weight { value unit } weighEvent }
        ... on SaleRecord { departureDate newOwnerName reference }
      }
    }
  }
}"""

PAGE = 500


class AgriWebbAdapter(SourceAdapter):
    source = "agriwebb"
    schema = {
        "agriwebb_animals": {
            "farm_id": "VARCHAR",
            "animal_id": "VARCHAR",
            "eid": "VARCHAR",
            "nlis_id": "VARCHAR",
            "species": "VARCHAR",
            "sex": "VARCHAR",
            "birth_date": "DATE",
            "breed": "VARCHAR",
            "fertility_status": "VARCHAR",
            "fate": "VARCHAR",
            "on_farm_date": "DATE",
            "off_farm_date": "DATE",
            "purchase_location_id": "VARCHAR",
        },
        "agriwebb_records": {
            "farm_id": "VARCHAR",
            "record_id": "VARCHAR",
            "animal_id": "VARCHAR",
            "record_type": "VARCHAR",
            "observation_date": "DATE",
            "weight_kg": "DOUBLE",
            "weigh_event": "VARCHAR",
            "new_owner": "VARCHAR",
        },
        "agriwebb_fields": {
            "farm_id": "VARCHAR",
            "field_id": "VARCHAR",
            "name": "VARCHAR",
            "total_area_ha": "DOUBLE",
            "grazable_area_ha": "DOUBLE",
            "land_use": "VARCHAR",
        },
    }

    def extract(self, farm: FarmRef) -> dict[str, Rows]:
        fields = self.transport(farm.agriwebb_farm_id, "fields", query=FIELDS_QUERY, farmId=farm.agriwebb_farm_id)
        animals = self._animals(farm)
        return {
            "agriwebb_fields": [
                {
                    "farm_id": farm.farm_id,
                    "field_id": f["id"],
                    "name": f["name"],
                    "total_area_ha": f["totalArea"],
                    "grazable_area_ha": f["grazableArea"],
                    "land_use": f["landUse"],
                }
                for f in fields["data"]["fields"]
            ],
            "agriwebb_animals": [self._animal_row(farm, a) for a in animals],
            "agriwebb_records": [self._record_row(farm, a["animalId"], r) for a in animals for r in a["records"]],
        }

    def _animals(self, farm: FarmRef) -> list[dict]:
        out, skip, total = [], 0, None
        while total is None or skip < total:
            page = self.transport(
                farm.agriwebb_farm_id,
                "animals",
                query=ANIMALS_QUERY,
                farmId=farm.agriwebb_farm_id,
                limit=PAGE,
                skip=skip,
            )["data"]["animalsWithCount"]
            total, batch = page["nonPagedCount"], page["animals"]
            out += batch
            skip += len(batch)
            if not batch:
                break
        return out

    @staticmethod
    def _animal_row(farm: FarmRef, a: dict) -> dict:
        ident, ch, st = a["identity"], a["characteristics"], a["state"]
        nlis = next(
            (t["vid"] for t in ident.get("tags") or [] if t["type"] == "nlis" and t.get("state") in (None, "active")),
            None,
        )
        return {
            "farm_id": farm.farm_id,
            "animal_id": a["animalId"],
            "eid": ident.get("eid"),
            "nlis_id": nlis,
            "species": ch.get("speciesCommonName"),
            "sex": ch.get("sex"),
            "birth_date": ms_to_date(ch.get("birthDate")),
            "breed": ch.get("breedAssessed"),
            "fertility_status": st.get("fertilityStatus"),
            "fate": st.get("fate"),
            "on_farm_date": ms_to_date(st.get("onFarmDate")),
            "off_farm_date": ms_to_date(st.get("offFarmDate")),
            "purchase_location_id": a.get("purchaseLocationId"),
        }

    @staticmethod
    def _record_row(farm: FarmRef, animal_id: str, r: dict) -> dict:
        weight = r.get("weight") or {}
        kg = weight.get("value") if weight.get("unit", "kg") == "kg" else None
        return {
            "farm_id": farm.farm_id,
            "record_id": r["recordId"],
            "animal_id": animal_id,  # not on the Record interface; records are nested under their animal
            "record_type": r["recordType"],
            "observation_date": ms_to_date(r["observationDate"]),
            "weight_kg": kg,
            "weigh_event": r.get("weighEvent"),
            "new_owner": r.get("newOwnerName"),
        }


class AgriWebbClient:
    """Live GraphQL transport. Auth per https://docs.agriwebb.com/authentication: API key or OAuth2 bearer token."""

    def __init__(self, headers: dict[str, str], url: str = API_URL, http: HttpClient | None = None):
        self.url = url
        self.http = http or HttpClient(headers)

    @classmethod
    def from_env(cls) -> "AgriWebbClient":
        if key := os.getenv("AGRIWEBB_API_KEY"):
            headers = {"x-api-key": key}
        elif token := os.getenv("AGRIWEBB_ACCESS_TOKEN"):
            headers = {"Authorization": f"Bearer {token}"}
        else:
            raise RuntimeError("Set AGRIWEBB_API_KEY or AGRIWEBB_ACCESS_TOKEN (see docs/REAL_DATA.md)")
        return cls(headers, os.getenv("AGRIWEBB_API_URL") or API_URL)

    def __call__(self, key: str, operation: str | None = None, *, query: str, **variables: Any) -> dict:
        response = self.http.post_json(self.url, {"query": query, "variables": variables})
        if response.get("errors"):  # an error in any field nulls the whole response
            raise RuntimeError(f"AgriWebb {operation} query failed: {response['errors'][0].get('message')}")
        return response
