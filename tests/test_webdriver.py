import os
import time
from pathlib import Path

import pytest

import webdriver

DAY_SECONDS = 24 * 60 * 60


@pytest.fixture
def cached_profile(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> Path:
    """A local profile holding one file and an empty cache, with no driver download and no browser."""
    source = tmp_path / 'source'
    source.mkdir()
    (source / 'prefs.js').write_text('new')
    monkeypatch.setattr(webdriver, 'firefox_profile_path', lambda: str(source))
    monkeypatch.setattr(webdriver, 'DEFAULT_USER_HOME_CACHE_PATH', str(tmp_path / 'cache'))
    monkeypatch.setattr(webdriver, 'geckodriver_path', lambda: 'geckodriver')
    monkeypatch.setattr('selenium.webdriver.Firefox', lambda service, options: options.arguments)
    return tmp_path / 'cache' / 'firefox.profile'


def cache_copy(cached_profile: Path, *, age_days: int) -> None:
    cached_profile.mkdir(parents=True)
    (cached_profile / 'prefs.js').write_text('old')
    modified = time.time() - age_days * DAY_SECONDS
    os.utime(cached_profile, (modified, modified))


def test_firefox_copies_the_local_profile_the_first_time(cached_profile: Path) -> None:
    arguments: object = webdriver.firefox(use_local_profile=True)
    assert arguments == ['-profile', str(cached_profile)]
    assert (cached_profile / 'prefs.js').read_text() == 'new'


@pytest.mark.parametrize(('age_days', 'expected'), [(1, 'old'), (30, 'new')])
def test_firefox_copies_the_local_profile_again_once_stale(cached_profile: Path, age_days: int, expected: str) -> None:
    cache_copy(cached_profile, age_days=age_days)
    webdriver.firefox(use_local_profile=True)
    assert (cached_profile / 'prefs.js').read_text() == expected
