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
from PyQt5.QtWidgets import QApplication, QLabel, QLineEdit, QMessageBox, QPushButton

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "gui-smoke"
failures = []
warnings = []  # texts of warning dialogs
results = []   # simulation results, in the order they were calculated
passed = []


def report(line, level="notice"):
    """Prints a line; on GitHub Actions it also becomes an annotation (at most 10 per level are kept)."""
    print(line, flush=True)
    if os.environ.get("GITHUB_ACTIONS"):
        print("::{} title=GUI check::{}".format(level, line), flush=True)


def check(condition, text):
    if condition:
        print("PASS " + text, flush=True)
        passed.append(text)
    else:
        report("FAIL " + text, "error")
        failures.append(text)


def cut_off(window):
    """Texts of labels and buttons that another button or field covers, or that run out of the window."""
    size = window.geometry()  # window.width is a number in these tools
    others = window.findChildren((QLineEdit, QPushButton))
    bad = []
    for widget in window.findChildren((QLabel, QPushButton)):
        text = widget.text()
        if not text or text.startswith("|"):  # icon-only buttons and the decorative line
            continue
        area = widget.geometry()
        area.setWidth(widget.sizeHint().width())  # the room the text needs
        covered = any(other is not widget and other.geometry().intersects(area) for other in others)
        if covered or area.right() > size.width() or area.bottom() > size.height():
            bad.append(repr(text[:40]))
    return bad


def outside_screen(windows):
    """Titles of the windows that do not lie inside the visible part of the screen."""
    return [w.windowTitle() for w in windows
            if not w.screen().availableGeometry().contains(w.frameGeometry())]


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
    clipped = cut_off(window)
    check(clipped == [], "{}: labels and buttons fit{}".format(folder, "" if not clipped else ": " + "; ".join(clipped)))
    check(outside_screen([window]) == [], folder + ": input window is inside the screen")
    window.grab().save(str(OUT / (folder + "-window.png")))
    press("Simulate")
    QTest.qWait(1500)  # plot windows must still be there after a moment
    managers = [plt.figure(number).canvas.manager for number in plt.get_fignums()]
    titles = [manager.get_window_title() for manager in managers if manager.window.isVisible()]
    check(len(titles) == (2 if folder.endswith("ASE") else 3), "{}: plot windows open: {}".format(folder, titles))
    outside = outside_screen([manager.window for manager in managers])
    check(outside == [], "{}: plot windows are inside the screen{}".format(
        folder, "" if not outside else ": not " + "; ".join(outside)))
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
        screen = app.primaryScreen()
        ratio = screen.devicePixelRatio()
        report("{} | Python {} | Qt display: {}, {}x{} units at {:.0f} % scaling".format(
            platform.platform(), platform.python_version(), app.platformName(), screen.size().width(),
            screen.size().height(), 100 * ratio * screen.logicalDotsPerInch() / 96))
        record_results()
        try_tool("PowerEvolutionASE", [(0, 0, 217.0)])
        try_tool("PowerEvolutionReflection", [(0, "amplified_signal", 448.0), (0, "backreflection", 159.1),
                                              (1, 1, 587.7)])
    except Exception:
        traceback.print_exc()
        check(False, "the check itself stopped with: " + traceback.format_exc().strip().splitlines()[-1])
    report("{} of {} checks passed".format(len(passed), len(passed) + len(failures)))
    app.exit(1 if failures else 0)


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    spec = importlib.util.spec_from_file_location("startup", ROOT / "PowerEvolutionASE" / "main.py")
    startup = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(startup)
    app = startup.create_application()  # the same start-up, with display scaling, as the tools themselves
    app.setQuitOnLastWindowClosed(False)
    timer = QTimer()
    timer.timeout.connect(close_dialog)
    timer.start(100)
    QTimer.singleShot(0, run_checks)
    sys.exit(app.exec_())
