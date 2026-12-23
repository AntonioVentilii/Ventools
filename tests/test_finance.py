import pytest

import finance

MARKET_PAIRS = [
    ('XAU', 'USD'),
    ('XPT', 'USD'),
    ('XPD', 'EUR'),
    ('EUR', 'GBP'),
    ('EUR', 'USD'),
    ('GBP', 'CHF'),
    ('AUD', 'NZD'),
    ('NZD', 'CAD'),
    ('USD', 'CAD'),
    ('USD', 'JPY'),
    ('USD', 'CNH'),
    ('CAD', 'CHF'),
    ('CAD', 'JPY'),
    ('CHF', 'JPY'),
    ('CHF', 'SEK'),
    ('NOK', 'SEK'),
    ('NOK', 'JPY'),
    ('SGD', 'JPY'),
]


@pytest.mark.parametrize(('base', 'quote'), MARKET_PAIRS)
def test_cross_follows_the_market_whatever_the_argument_order(base: str, quote: str) -> None:
    assert finance.cross(base, quote) == base + quote
    assert finance.cross(quote, base) == base + quote


def test_cross_keeps_the_case_and_adds_the_separator() -> None:
    assert finance.cross('usd', 'eur', sep='/') == 'eur/usd'


def test_cross_keeps_the_given_order_of_two_unranked_currencies() -> None:
    assert finance.cross('SGD', 'HKD') == 'SGDHKD'
    assert finance.cross('HKD', 'SGD') == 'HKDSGD'
