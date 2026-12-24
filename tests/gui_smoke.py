"""Opens both tools on the real display, presses Simulate with the sample values and checks what appears.

Run from the repository folder:  uv run python tests/gui_smoke.py
Windows open and close by themselves. Pictures of them are saved in the folder gui-smoke.
"""
import importlib.util
import os
import platform
import sys
import traceback
from pathlib import Path

from PyQt5.QtCore import Qt, QTimer
from PyQt5.QtTest import QTest
from PyQt5.QtWidgets import QApplication, QMessageBox, QPushButton

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "gui-smoke"
failures = []
warnings = []  # texts of warning dialogs
results = []   # simulation results, in the order they were calculated


def report(line):
    print(line, flush=True)
    if os.environ.get("GITHUB_ACTIONS"):
        print("::notice title=GUI check::" + line, flush=True)


def check(condition, text):
    report(("PASS " if condition else "FAIL ") + text)
    if not condition:
        failures.append(text)


def close_dialog():
    box = app.activeModalWidget()
    if isinstance(box, QMessageBox):
        if box.icon() == QMessageBox.Warning:
            warnings.append(box.text())
        box.button(QMessageBox.Ok).click()


def record_results():
    from pyfiberamp.dynamic import DynamicSimulation
    from pyfiberamp.steady_state import SteadyStateSimulation
    for solver in (DynamicSimulation, SteadyStateSimulation):
        def run(simulation, *args, _run=solver.run, **kwargs):
            result = _run(simulation, *args, **kwargs)
            results.append(result)
            return result
        solver.run = run


def try_tool(folder, expected):
    """expected: list of (run number, channel, power in mW)."""
    import matplotlib.pyplot as plt
    spec = importlib.util.spec_from_file_location(folder, ROOT / folder / "main.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    window = module.App()
    buttons = {button.text(): button for button in window.findChildren(QPushButton)}

    def press(name):
        QTest.mouseClick(buttons[name], Qt.LeftButton)
        app.processEvents()

    warnings.clear()
    results.clear()
    press("Sample Parameters")
    press("Reset Default Parameters")
    check(window.isVisible(), folder + ": input window is open")
    window.grab().save(str(OUT / (folder + "-window.png")))
    press("Simulate")
    QTest.qWait(1500)  # plot windows must still be there after a moment
    managers = [plt.figure(number).canvas.manager for number in plt.get_fignums()]
    titles = [manager.get_window_title() for manager in managers if manager.window.isVisible()]
    check(len(titles) == (2 if folder.endswith("ASE") else 3), "{}: plot windows open: {}".format(folder, titles))
    for number, manager in enumerate(managers, 1):
        manager.window.grab().save(str(OUT / "{}-plot{}.png".format(folder, number)))
    for run, channel, power in expected:
        found = results[run].make_result_dict()[channel]["output_power"] * 1000
        check(abs(found - power) <= 1, "{}: run {} {} = {:.1f} mW (expected {})".format(
            folder, run + 1, channel, found, power))
    check(warnings == [], "{}: no warning with the sample values".format(folder))

    plt.close("all")
    window.coreRadius.setText("abc")
    press("Simulate")
    check(len(warnings) == 1 and "Core Radius" in warnings[0] and plt.get_fignums() == [],
          "{}: invalid input gives a message and no plot".format(folder))
    window.close()


def run_checks():
    try:
        report("{} | Python {} | Qt display: {}".format(
            platform.platform(), platform.python_version(), app.platformName()))
        record_results()
        try_tool("PowerEvolutionASE", [(0, 0, 217.0)])
        try_tool("PowerEvolutionReflection", [(0, "amplified_signal", 448.0), (0, "backreflection", 159.1),
                                              (1, 1, 587.7)])
    except Exception:
        traceback.print_exc()
        check(False, "the check itself stopped with: " + traceback.format_exc().strip().splitlines()[-1])
    app.exit(1 if failures else 0)


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    app = QApplication(sys.argv)
    app.setQuitOnLastWindowClosed(False)
    timer = QTimer()
    timer.timeout.connect(close_dialog)
    timer.start(100)
    QTimer.singleShot(0, run_checks)
    sys.exit(app.exec_())
