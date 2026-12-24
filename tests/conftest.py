"""Shared set-up: load either tool without a screen and record what it shows and calculates."""
import importlib.util
import os
from pathlib import Path

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
os.environ.setdefault("MPLBACKEND", "Agg")

import matplotlib.pyplot as plt
import pytest
from PyQt5.QtWidgets import QApplication, QMessageBox

ROOT = Path(__file__).resolve().parents[1]
APP = QApplication.instance() or QApplication([])


class Tool:
    def __init__(self, window):
        self.window = window
        self.warnings = []  # texts of warning dialogs
        self.results = []   # simulation results, in the order they were calculated

    def run(self, **inputs):
        """Sample and default values, with any field overridden, then press Simulate."""
        self.window.sample_parameters()
        self.window.reset_default_parameters()
        for field, value in inputs.items():
            getattr(self.window, field).setText(value)
        self.window.on_click()

    def output_mw(self, run, channel):
        return self.results[run].make_result_dict()[channel]["output_power"] * 1000


@pytest.fixture
def load_tool(monkeypatch):
    def load(folder):
        spec = importlib.util.spec_from_file_location(folder, ROOT / folder / "main.py")
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        tool = Tool(module.App())

        def fake_exec(box):
            if box.icon() == QMessageBox.Warning:
                tool.warnings.append(box.text())
            return QMessageBox.Ok

        monkeypatch.setattr(QMessageBox, "exec_", fake_exec)
        monkeypatch.setattr(plt, "show", lambda *args, **kwargs: None)
        for name in ("SteadyStateSimulation", "DynamicSimulation"):
            solver = getattr(module, name, None)
            if solver is None:
                continue

            def recording_run(simulation, *args, _run=solver.run, **kwargs):
                result = _run(simulation, *args, **kwargs)
                tool.results.append(result)
                return result

            monkeypatch.setattr(solver, "run", recording_run)
        return tool

    yield load
    plt.close("all")
