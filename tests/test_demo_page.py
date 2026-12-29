"""The demo page repeats the herd check in JavaScript. These gates stop the two, or the built page, drifting apart."""

import json
import random
import shutil
import subprocess
from pathlib import Path

import pytest

from herdproof.herd_check import Herd, check

ROOT = Path(__file__).parents[1]
PAGE = (ROOT / "src/herdproof/web/index.html").read_text(encoding="utf-8")
NODE = shutil.which("node")
JS_NAMES = {"moved_on": "on", "moved_off": "off"}


def script(start: str, end: str) -> str:
    return PAGE[PAGE.index(start) : PAGE.index(end)]


@pytest.mark.skipif(not NODE, reason="needs Node.js to run the page's code")
def test_page_and_python_give_the_same_result() -> None:
    rng = random.Random(1)
    cases = []
    for _ in range(2000):
        start = rng.choice([0, 3, 100, 5000])
        parts = {k: rng.randint(0, start // 2 + 2) for k in ("births", "purchases", "deaths", "sales", "away")}
        near = start + parts["births"] + parts["purchases"] - parts["deaths"] - parts["sales"]
        cases.append(
            {
                "opening": start,
                **parts,
                "declared": max(0, near + rng.randint(-3, 3) * (start // 100 + 1)),
                "moved_on": max(0, parts["purchases"] + rng.randint(-3, 3)),
                "moved_off": max(0, parts["sales"] + parts["away"] + rng.randint(-3, 3)),
            }
        )
    named = [{JS_NAMES.get(k, k): v for k, v in c.items()} for c in cases]
    code = (
        "const fmt = String;"
        + script("const herdSlack =", "// What to ask next")
        + f"console.log(JSON.stringify({json.dumps(named)}.map(herdCheck)))"
    )
    out = json.loads(
        subprocess.run([NODE, "-"], input=code, capture_output=True, text=True, encoding="utf-8", check=True).stdout
    )
    refused = 0
    for case, js in zip(cases, out, strict=True):
        try:
            herd = Herd(**case)
        except ValueError:
            refused += 1
            assert not js["valid"], case
            continue
        assert js["valid"], case
        assert (js["expected"], js["moved"]) == (herd.expected, herd.moved), case
        assert [(c["diff"], c["ok"]) for c in js["checks"]] == [(c.diff, c.ok) for c in check(herd)], case
    assert 0 < refused < len(cases)


def test_built_demo_is_up_to_date() -> None:
    before, after = PAGE.split("/*__HERDPROOF_DATA__*/null")
    demo = (ROOT / "demo/index.html").read_text(encoding="utf-8")
    assert demo.startswith(before) and demo.endswith(after), "run: uv run herdproof export-demo"


def test_page_cannot_send_data_out() -> None:
    policy = PAGE[PAGE.index("Content-Security-Policy") : PAGE.index("<title>")]
    assert "default-src 'none'" in policy and "form-action 'none'" in policy
    assert "connect-src" not in policy, "the page promises that nothing is uploaded"
