import argparse
import asyncio
from pathlib import Path

import pytest

from review import build_options, is_reviewable, make_read_guard, positive_float, positive_int

ROOT = Path(__file__).parent.resolve()
ALLOWED = {"review.py"}


def decision(tool_input):
    guard = make_read_guard(ROOT, ALLOWED)
    result = asyncio.run(guard({"tool_input": tool_input}, None, None))
    return result.get("hookSpecificOutput", {}).get("permissionDecision", "allow")


def test_allows_listed_file():
    assert decision({"file_path": "review.py"}) == "allow"


def test_allows_listed_file_by_absolute_path():
    assert decision({"file_path": str(ROOT / "review.py")}) == "allow"


def test_allows_path_that_resolves_to_listed_file():
    assert decision({"file_path": "somedir/../review.py"}) == "allow"


def test_denies_env_file():
    assert decision({"file_path": ".env"}) == "deny"


def test_denies_path_outside_project():
    assert decision({"file_path": "../review.py"}) == "deny"


def test_denies_system_file():
    assert decision({"file_path": "C:/Windows/win.ini"}) == "deny"


def test_denies_call_without_path():
    assert decision({}) == "deny"


def test_filters_files():
    assert is_reviewable(Path("app.py"))
    assert is_reviewable(Path("src/app.py"))
    assert not is_reviewable(Path(".env"))
    assert not is_reviewable(Path("my_secret.py"))
    assert not is_reviewable(Path("photo.png"))


def test_filters_sensitive_folders():
    assert not is_reviewable(Path("secrets/config.yaml"))
    assert not is_reviewable(Path("credentials/settings.py"))


def test_positive_numbers():
    assert positive_int("5") == 5
    assert positive_float("0.25") == 0.25
    for bad in ["0", "-1"]:
        with pytest.raises(argparse.ArgumentTypeError):
            positive_int(bad)
    for bad in ["0", "-0.5", "nan"]:
        with pytest.raises(argparse.ArgumentTypeError):
            positive_float(bad)


def test_options_are_isolated_from_account_settings():
    options = build_options(ROOT, ["review.py"], "sonnet", 20, 0.5)
    assert options.setting_sources == []
    assert options.strict_mcp_config is True
    assert options.mcp_servers == {}
    assert options.tools == ["Read"]