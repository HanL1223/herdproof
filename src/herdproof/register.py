"""The herd register: HerdProof's own dataset, built only from checks whose farmer agreed on Form 2.

It joins three facts that sit apart today: what the lender was told, what the records explain, and why they differ.
It never holds a name, PIC, tag number, exact place or lender, and never any figure from the NLIS report.
"""

import hmac
import secrets
import sqlite3
from dataclasses import dataclass
from pathlib import Path
from statistics import median

from herdproof.herd_check import Herd

CONSENT_VERSION = "2026-12-25"
REGIONS = ("ACT", "NSW", "NT", "QLD", "SA", "TAS", "VIC", "WA")  # broad on purpose
MIN_FARMS = 5  # smallest group that may leave the register
REASONS = ("none", "agistment", "own_other_land", "late_record", "count_date", "not_in_loan", "error", "unexplained")
OUTCOMES = ("open", "explained", "corrected", "recounted", "loan_changed", "not_settled")
BANDS = ((200, "under 200"), (500, "200-499"), (1000, "500-999"), (5000, "1,000-4,999"))

DDL = f"""
create table if not exists records (
    receipt text primary key, check_code text unique not null, farm_code text not null, consent_version text not null,
    learning integer not null, group_results integer not null, region text not null, opening integer not null,
    births integer not null, purchases integer not null, deaths integer not null, sales integer not null,
    declared integer not null, expected integer not null, away integer not null,
    reason text not null check (reason in {REASONS}),
    outcome text not null default 'open' check (outcome in {OUTCOMES}), check (learning or group_results)
);"""


@dataclass(frozen=True)
class Consent:
    """The two boxes on Form 2 that let a check be kept. Both start unticked."""

    learning: bool = False
    group_results: bool = False


def connect(path: Path) -> sqlite3.Connection:
    """Open the register. Its key file sits beside it, so protect the whole folder."""
    path.parent.mkdir(parents=True, exist_ok=True)
    key_file = path.with_suffix(".key")
    if not path.exists() and not key_file.exists():
        key_file.touch(mode=0o600)
        key_file.write_text(secrets.token_hex(32))
    if not key_file.exists():
        raise ValueError(f"The register's key file is missing: {key_file}")
    key = key_file.read_text().strip().encode()
    if not key:
        raise ValueError(f"The key file is empty: {key_file}")
    con = sqlite3.connect(path)
    path.chmod(0o600)
    con.execute("pragma secure_delete = on")  # deleted records are wiped from the file, not only unlinked
    mark = int(_code(key, "register")[:7], 16)
    if con.execute("pragma user_version").fetchone()[0] not in (0, mark):
        raise ValueError("Wrong key for this register")
    con.execute(f"pragma user_version = {mark}")
    con.executescript(DDL)
    con.create_function("code", -1, lambda *parts: _code(key, *parts), deterministic=True)
    return con


def _code(key: bytes, *parts: str) -> str:
    """A scrambled code. Without the key, nobody can work out the farm behind it."""
    return hmac.new(key, "|".join(" ".join(p.split()).lower() for p in parts).encode(), "sha256").hexdigest()[:16]


def add(
    con: sqlite3.Connection, h: Herd, consent: Consent, farm: str, counted_on: str, region: str, reason: str
) -> str:
    """Store one consented check and return the receipt the farmer uses to change their mind."""
    if not (consent.learning or consent.group_results):
        raise ValueError("the farmer did not agree to keep it")
    if not farm.strip() or not counted_on.strip():
        raise ValueError("farm and counted_on are needed")
    if region not in REGIONS:
        raise ValueError(f"region must be one of: {', '.join(REGIONS)}")
    if reason not in REASONS:
        raise ValueError(f"reason must be one of: {', '.join(REASONS)}")
    farm_code, check_code = con.execute(
        "select code('farm', ?), code('check', ?, ?)", [farm, farm, counted_on]
    ).fetchone()
    if con.execute("select 1 from records where check_code = ?", [check_code]).fetchone():
        raise ValueError("already in the register")
    row = {
        "receipt": f"HPR-{secrets.token_hex(4).upper()}",
        "check_code": check_code,
        "farm_code": farm_code,
        "consent_version": CONSENT_VERSION,
        "learning": consent.learning,
        "group_results": consent.group_results,
        "region": region,
        "reason": reason,
        "expected": h.expected,
        **{k: v for k, v in vars(h).items() if k not in ("moved_on", "moved_off")},  # NLIS figures are never kept
    }
    with con:
        con.execute(f"insert into records ({', '.join(row)}) values ({', '.join('?' * len(row))})", list(row.values()))
    return row["receipt"]


def withdraw(con: sqlite3.Connection, receipt: str) -> int:
    """Delete every check of the receipt's farm. Returns how many were deleted."""
    with con:
        return con.execute(
            "delete from records where farm_code = (select farm_code from records where receipt = ?)", [receipt]
        ).rowcount


def set_outcome(con: sqlite3.Connection, receipt: str, outcome: str) -> bool:
    """Record how the gap was settled. Only the farmer or the lender can tell us."""
    if outcome not in OUTCOMES:
        raise ValueError(f"outcome must be one of: {', '.join(OUTCOMES)}")
    with con:
        return con.execute("update records set outcome = ? where receipt = ?", [outcome, receipt]).rowcount == 1


def _band(cattle: int) -> str:
    return next((name for limit, name in BANDS if cattle < limit), "5,000 and over")


def group_results(con: sqlite3.Connection) -> tuple[list[dict], int]:
    """Group results that are safe to share, and how many farms are held back. Each farm counts once: the check added last."""
    groups: dict[str, list[tuple[float, str, str]]] = {}
    query = """
        select region, declared, expected, reason, outcome from records r
        where group_results and rowid = (select max(rowid) from records where farm_code = r.farm_code and group_results)"""
    for region, declared, expected, reason, outcome in con.execute(query):
        groups.setdefault(region, []).append((abs(declared - expected) / max(declared, expected, 1), reason, outcome))
    rows = [
        {
            "region": region,
            "farms": len(farms),
            "median_gap_pct": round(100 * median(gap for gap, _, _ in farms), 1),
            "with_reason_pct": round(
                100 * sum(reason not in ("none", "unexplained") for _, reason, _ in farms) / len(farms)
            ),
            "settled_pct": round(
                100 * sum(outcome not in ("open", "not_settled") for *_, outcome in farms) / len(farms)
            ),
        }
        for region, farms in sorted(groups.items())
        if len(farms) >= MIN_FARMS
    ]
    return rows, sum(len(farms) for farms in groups.values() if len(farms) < MIN_FARMS)


def training_rows(con: sqlite3.Connection) -> list[dict]:
    """De-identified rows for our own models: shares and size bands, not herd counts or codes. Small regions left out."""
    query = """
        select region, opening, births, purchases, deaths, sales, declared, expected, reason, outcome from records
        where learning and region in (
            select region from records where learning group by region having count(distinct farm_code) >= ?
        ) order by random()"""
    rows = []
    for region, opening, births, purchases, deaths, sales, declared, expected, reason, outcome in con.execute(
        query, [MIN_FARMS]
    ):
        base = max(opening + purchases, 1)
        shares = {
            "births": births,
            "purchases": purchases,
            "deaths": deaths,
            "sales": sales,
            "gap": declared - expected,
        }
        rows.append(
            {
                "region": region,
                "size": _band(expected),
                **{f"{name}_pct": round(100 * n / base) for name, n in shares.items()},
                "reason": reason,
                "outcome": outcome,
            }
        )
    return rows
