import sqlite3
from pathlib import Path

import pytest

from herdproof import register
from herdproof.herd_check import Herd
from herdproof.register import Consent

BOTH = Consent(learning=True, group_results=True)
HERD = Herd(opening=620, births=240, purchases=60, deaths=12, sales=260, declared=700, moved_on=61, moved_off=291)


@pytest.fixture
def con(tmp_path: Path) -> sqlite3.Connection:
    return register.connect(tmp_path / "herd.db")


def keep(con: sqlite3.Connection, farm: str, consent: Consent = BOTH, on: str = "2026-06-30") -> str:
    return register.add(con, HERD, consent, farm, on, "VIC", "agistment")


def test_nothing_is_kept_without_a_yes(con: sqlite3.Connection) -> None:
    with pytest.raises(ValueError, match="did not agree"):
        keep(con, "Farm 1", Consent())


def test_no_name_or_nlis_figure_is_stored(con: sqlite3.Connection) -> None:
    keep(con, "Smith Family Farm")
    stored = dict(
        zip(
            [c[1] for c in con.execute("pragma table_info(records)")],
            con.execute("select * from records").fetchone(),
            strict=True,
        )
    )
    assert "smith" not in str(stored).lower()
    assert not {HERD.moved_on, HERD.moved_off} & set(stored.values())


def test_group_results_need_five_different_farms(con: sqlite3.Connection) -> None:
    for month in range(1, 7):
        keep(con, "One farm", on=f"2026-{month:02}-01")
    assert register.group_results(con) == ([], 1)
    for n in range(4):
        keep(con, f"Farm {n}")
    rows, held_back = register.group_results(con)
    assert (rows[0]["farms"], held_back) == (5, 0)


def test_each_choice_is_separate(con: sqlite3.Connection) -> None:
    for n in range(5):
        keep(con, f"Farm {n}", Consent(learning=True))
    assert register.group_results(con) == ([], 0)
    rows = register.training_rows(con)
    assert len(rows) == 5
    assert "opening" not in rows[0]


def test_withdraw_deletes_every_check_of_the_farm(con: sqlite3.Connection) -> None:
    receipt = keep(con, "Farm 1")
    keep(con, "Farm 1", on="2027-06-30")
    keep(con, "Farm 2")
    assert register.withdraw(con, receipt) == 2
    assert con.execute("select count(*) from records").fetchone()[0] == 1


def test_one_farm_typed_differently_is_one_farm(con: sqlite3.Connection) -> None:
    receipt = keep(con, "QBRJ 1293")
    keep(con, " qbrj  1293 ", on="2027-06-30")
    assert register.withdraw(con, receipt) == 2


def test_withdrawn_text_leaves_the_file(tmp_path: Path) -> None:
    con = register.connect(tmp_path / "herd.db")
    receipt = keep(con, "Farm 1")
    register.withdraw(con, receipt)
    con.close()
    assert receipt.encode() not in (tmp_path / "herd.db").read_bytes()


def test_the_wrong_key_does_not_open(tmp_path: Path) -> None:
    register.connect(tmp_path / "herd.db").close()
    (tmp_path / "herd.key").write_text("another key")
    with pytest.raises(ValueError, match="Wrong key"):
        register.connect(tmp_path / "herd.db")


def test_a_register_without_its_key_does_not_open(tmp_path: Path) -> None:
    register.connect(tmp_path / "herd.db").close()
    (tmp_path / "herd.key").unlink()
    with pytest.raises(ValueError, match="key file is missing"):
        register.connect(tmp_path / "herd.db")
