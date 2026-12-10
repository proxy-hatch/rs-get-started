"""Run the program as `python -m rs_get_started` does, inside this process."""

import runpy
import sys

import pytest


def test_hello_prints_the_greeting_and_exits_zero(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    monkeypatch.setattr(sys, "argv", ["rs_get_started", "hello"])

    with pytest.raises(SystemExit) as exited:
        runpy.run_module("rs_get_started", run_name="__main__")

    assert exited.value.code == 0
    assert capsys.readouterr().out == "Hello, world!\n"
