import io

import pytest
import requests

import finance


def respond(monkeypatch: pytest.MonkeyPatch, status: int, body: bytes) -> list[str]:
    """Answer every request with the given response and return the list the requested URLs are added to."""
    urls: list[str] = []

    def get(url: str, *, timeout: float, **_: object) -> requests.Response:
        assert timeout > 0
        urls.append(url)
        response = requests.Response()
        response.status_code = status
        response.raw = io.BytesIO(body)
        return response

    monkeypatch.setattr(requests, 'get', get)
    return urls


QUOTE = b'{"chart": {"result": [{"meta": {"regularMarketPrice": 7.25}}], "error": null}}'
NOT_FOUND = b'{"chart": {"result": null, "error": {"code": "Not Found"}}}'


@pytest.mark.parametrize(('from_curr', 'to_curr'), [('USD', 'CNH'), ('USD', 'CNY'), ('CNH', 'USD'), ('CNH', 'CNY')])
def test_fx_rate_asks_for_the_requested_pair(monkeypatch: pytest.MonkeyPatch, from_curr: str, to_curr: str) -> None:
    urls = respond(monkeypatch, 200, QUOTE)
    assert finance.fx_rate(from_curr, to_curr) == 7.25
    assert urls == [f'https://query1.finance.yahoo.com/v8/finance/chart/{from_curr}{to_curr}=X']


def test_fx_rate_is_one_for_the_same_currency(monkeypatch: pytest.MonkeyPatch) -> None:
    urls = respond(monkeypatch, 200, QUOTE)
    assert finance.fx_rate('EUR', 'eur') == 1
    assert urls == []


def test_fx_rate_raises_when_the_pair_is_not_quoted(monkeypatch: pytest.MonkeyPatch) -> None:
    respond(monkeypatch, 404, NOT_FOUND)
    with pytest.raises(requests.HTTPError):
        finance.fx_rate('USD', 'ZZZ')
