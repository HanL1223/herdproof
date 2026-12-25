import pytest

from herdproof.herd_check import Herd, check


def flagged(**numbers: int) -> list[str]:
    base = dict.fromkeys(("births", "purchases", "deaths", "sales", "moved_on", "moved_off"), 0)
    return [c.name for c in check(Herd(**{**base, **numbers})) if not c.ok]


@pytest.mark.parametrize(
    ("numbers", "expected"),
    [
        ({"opening": 300, "declared": 300}, []),
        ({"opening": 300, "sales": 300, "moved_off": 300, "declared": 0}, []),  # whole herd sold
        ({"opening": 300, "sales": 300, "moved_off": 300, "declared": 300}, ["farm records", "official report"]),
        ({"opening": 5000, "declared": 5100}, []),  # inside 2%; the caller still shows the difference
        (
            {"opening": 5000, "purchases": 100, "moved_off": 100, "declared": 5100},
            ["cattle bought", "cattle sold or away", "official report"],
        ),
        ({"opening": 400, "moved_off": 100, "away": 100, "declared": 400}, []),  # agistment
    ],
)
def test_flags(numbers: dict[str, int], expected: list[str]) -> None:
    assert flagged(**numbers) == expected


@pytest.mark.parametrize(
    "numbers",
    [{"opening": 0, "declared": 0}, {"opening": 0, "sales": 260, "declared": 0}, {"opening": -1, "declared": 0}],
)
def test_impossible_numbers_are_refused(numbers: dict[str, int]) -> None:
    with pytest.raises(ValueError):
        flagged(**numbers)
