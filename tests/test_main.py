import builtins
import subprocess
from pathlib import Path
import sys
import os

import pytest

# Adjust import path so we can import main from the project directory
PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT))

import main


def test_run_streamlit_missing_file(tmp_path, monkeypatch):
    # Temporarily point ui path to a non-existent file
    monkeypatch.setattr(main, "__file__", str(tmp_path / "fake_main.py"))

    result = main.run_streamlit_with_options(port=8502, address="127.0.0.1", open_browser=False)
    assert result is False


def test_run_streamlit_invokes_subprocess(tmp_path, monkeypatch):
    # Create a fake ui/streamlit_app.py file
    project_dir = tmp_path / "project"
    ui_dir = project_dir / "ui"
    ui_dir.mkdir(parents=True)
    (ui_dir / "streamlit_app.py").write_text("# dummy streamlit app")

    # Point main.__file__ to our fake project main.py
    monkeypatch.setattr(main, "__file__", str(project_dir / "main.py"))

    called = {}

    def fake_run(args, check=False):
        called['args'] = args
        return 0

    monkeypatch.setattr(subprocess, "run", fake_run)

    result = main.run_streamlit_with_options(port=8503, address="0.0.0.0", open_browser=True)
    assert result is True
    assert called['args'][0] == sys.executable
    assert "streamlit" in called['args'][2]
    # ensure port and address are passed
    assert "--server.port" in called['args']
    assert str(8503) in called['args']
    assert "--server.address" in called['args']
    assert "0.0.0.0" in called['args']
