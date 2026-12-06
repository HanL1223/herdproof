"""Stdlib JSON-over-HTTPS client for live source pulls: request pacing, retry with backoff, Retry-After."""

import json
import random
import time
import urllib.error
import urllib.request
from email.utils import parsedate_to_datetime
from typing import Any

RETRY_STATUS = frozenset({429, 500, 502, 503, 504})
USER_AGENT = "herdproof-demo/0.1"


class HttpError(RuntimeError):
    pass


class HttpClient:
    def __init__(
        self, headers: dict[str, str] | None = None, *, min_interval: float = 0.2, retries: int = 5, timeout: float = 60
    ):
        self.headers = {"User-Agent": USER_AGENT, "Accept": "application/json", **(headers or {})}
        self.min_interval, self.retries, self.timeout = min_interval, retries, timeout
        self._last = 0.0

    def get_json(self, url: str) -> Any:
        return self._send(urllib.request.Request(url, headers=self.headers))

    def post_json(self, url: str, body: Any) -> Any:
        headers = {**self.headers, "Content-Type": "application/json"}
        return self._send(urllib.request.Request(url, data=json.dumps(body).encode(), headers=headers, method="POST"))

    def _send(self, request: urllib.request.Request) -> Any:
        for attempt in range(self.retries + 1):
            self._pace()
            try:
                with urllib.request.urlopen(request, timeout=self.timeout) as response:
                    return json.load(response)
            except urllib.error.HTTPError as e:
                if e.code not in RETRY_STATUS or attempt == self.retries:
                    body = e.read().decode("utf-8", "replace")[:500]
                    raise HttpError(f"{request.get_method()} {request.full_url} -> HTTP {e.code}: {body}") from e
                wait = _retry_after(e.headers.get("Retry-After")) or _backoff(attempt)
            except (urllib.error.URLError, TimeoutError) as e:
                if attempt == self.retries:
                    raise HttpError(f"{request.get_method()} {request.full_url} failed: {e}") from e
                wait = _backoff(attempt)
            time.sleep(wait)
        raise AssertionError("unreachable")

    def _pace(self) -> None:
        wait = self._last + self.min_interval - time.monotonic()
        if wait > 0:
            time.sleep(wait)
        self._last = time.monotonic()


def _backoff(attempt: int) -> float:
    return min(60.0, 2.0**attempt) + random.uniform(0, 1)


def _retry_after(value: str | None) -> float | None:
    if not value:
        return None
    if value.isdigit():
        return float(value)
    try:  # HTTP-date form
        return max(0.0, parsedate_to_datetime(value).timestamp() - time.time())
    except (TypeError, ValueError):
        return None
