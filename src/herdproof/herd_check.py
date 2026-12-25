"""The herd check: compare the number a lender was told with the farm's records and the official movements.

It compares numbers. It does not count cattle, and a gap is a question to ask, not proof of wrongdoing.
"""

from dataclasses import dataclass

SLACK_SHARE, SLACK_HEAD = 0.02, 2  # differences up to 2%, or 2 cattle, are ignored (provisional)


@dataclass(frozen=True)
class Herd:
    """The farmer's numbers from the start of the year to the date of the declared count."""

    opening: int
    births: int
    purchases: int
    deaths: int
    sales: int
    declared: int
    moved_on: int  # official NLIS report
    moved_off: int
    away: int = 0  # moved off this year but still owned

    def __post_init__(self) -> None:
        if any(not 0 <= n <= 1_000_000 for n in vars(self).values()):
            raise ValueError("Every number must be between 0 and 1,000,000")
        if self.expected < 0 or self.moved < 0 or self.opening + self.births + self.purchases == 0:
            raise ValueError("These numbers cannot be right. Check them")

    @property
    def expected(self) -> int:
        """What the farm's own records explain."""
        return self.opening + self.births + self.purchases - self.deaths - self.sales

    @property
    def moved(self) -> int:
        """The same sum using the official movements."""
        return self.opening + self.births - self.deaths + self.moved_on - self.moved_off + self.away


@dataclass(frozen=True)
class Check:
    name: str
    diff: int
    ok: bool


def check(h: Herd) -> list[Check]:
    pairs = (
        ("farm records", h.declared, h.expected),
        ("cattle bought", h.moved_on, h.purchases),
        ("cattle sold or away", h.moved_off, h.sales + h.away),
        ("official report", h.declared, h.moved),
    )
    return [Check(name, a - b, abs(a - b) <= max(SLACK_HEAD, SLACK_SHARE * max(a, b))) for name, a, b in pairs]
