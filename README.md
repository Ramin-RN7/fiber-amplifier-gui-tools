# Fiber amplifier GUI tools

Two small desktop programs (Python and PyQt5) for simulating a core-pumped ytterbium-doped fiber amplifier.
I wrote them on my own in 2022, during a lab internship at OTH Regensburg. The physics is calculated by the
open-source library [PyFiberAmp](https://github.com/Jomiri/pyfiberamp); my part is the program around it.

These are simulations only. None of the results have been compared with a measurement on real hardware.

**[Application report (PDF)](docs/yb-fiber-amplifier-application-report.pdf):** what the two tools calculate, worked
examples with the sample values, screenshots and the limits of the results. The report and the simulation runs
behind its tables were prepared with AI assistance in 2026.

## The two tools

**PowerEvolutionASE** shows how signal and pump power change along the fiber, how much of the ytterbium is
excited, and the forward and backward amplified spontaneous emission (ASE) spectra (steady-state solver).

![Input window of PowerEvolutionASE](docs/ase-window.png)
![Power along the fiber for the sample values](docs/ase-power.png)

**PowerEvolutionReflection** shows what happens when the fiber end is not angle-cleaved, so part of the signal
is reflected back into the amplifier. It runs the dynamic solver with and without the reflection, then the
steady-state solver with the reflection, so the two methods can be compared. Wavelengths are in metres, powers in
watts and background loss in 1/m.

![Input window of PowerEvolutionReflection](docs/reflection-window.png)
![Amplifier with end reflection for the sample values](docs/reflection-with.png)

With the sample values and the reflection, 448.0 mW arrives at the output end of the fiber (the "output" value in the
plot legend). About 430.1 mW actually leaves it, and 159.1 mW returns toward the input. Without the reflection,
587.7 mW leaves the fiber.

## What is mine and what is the library's

- **PyFiberAmp:** the fiber model, the spectra data, both solvers and the plots.
- **PyFiberAmp's examples:** the simulation set-up and sample values of the ASE tool follow the example in the
  library's README. The reflection tool follows the notebook
  [*Dynamic example 3 - Amplifier with end reflection*](https://github.com/Jomiri/pyfiberamp/blob/dbc1bad247d698ea7931c84c85fd89cf67286de7/examples/Dynamic%20example%203%20-%20Amplifier%20with%20end%20reflection.ipynb).
  Its three calculations (dynamic solver with and without the reflection, steady-state solver with it), the
  comparison between them and the sample values come from that notebook, and so does part of the "Information"
  text. The first sentence of the "About" text comes from the library's README.
- **My work (2022):** the two graphical interfaces around these calculations, the input fields with sample and
  default values, the input error handling and the help buttons. I sent the code to the author of PyFiberAmp and
  adjusted the program after his feedback.

## Changes made in 2026 (AI-assisted)

Before publishing, I updated the tools with AI assistance. Each change is in a separate commit.

- Replaced the bundled pictures with Qt's standard icons, rewrote the help texts and fixed typos.
- Corrected the background loss unit: PyFiberAmp expects 1/m, not dB/km.
- Added checks for values that crashed the program, and a message when a calculation fails.
- Added a warning when the two solvers disagree in the reflection tool.
- Fixed display problems: plot windows closing right after opening, cut-off labels and overlapping buttons.
  Named the plot windows.
- Made the programs follow Windows display scaling. Before, at 125 % and above, the info icons covered parts of
  the labels. Plot windows that would not fit on the screen are made smaller.
- Made the reflection tool refuse a spatial grid that is too coarse for the dynamic solver, and the ASE tool
  refuse fibers that can use up all the memory.
- Moved SciPy from 1.9.3 to 1.11.4. The old version crashed on a processor with AMD's Zen 5 design, which its
  maths library does not recognise. The results did not change.
- Added the tests, the check of the real windows, the GitHub Actions workflow, the requirements files and this
  README.

The [first commit](https://github.com/Ramin-RN7/fiber-amplifier-gui-tools/commit/1e820d693c9f378a8a3f8a6f414a40e16f607bbd)
holds the 2022 program files. They differ from my originals in one way: three help
texts that I had copied from websites are replaced by a placeholder. The pictures, the Word copies of the code
and my internship report are not part of this repository. That commit is kept for comparison; with the library
versions below, its plot windows close right after opening.

## Install and run

You need Git and [uv](https://docs.astral.sh/uv/). On Windows 11 both can be installed with
`winget install --id Git.Git -e` and `winget install --id astral-sh.uv -e` (open a new terminal afterwards).
Use Python 3.10, which `uv` downloads if it is missing; newer versions cannot load the library's data files.

```
git clone https://github.com/Ramin-RN7/fiber-amplifier-gui-tools.git
cd fiber-amplifier-gui-tools
uv venv --python 3.10
uv pip install -r requirements.txt
uv run python PowerEvolutionASE/main.py
uv run python PowerEvolutionReflection/main.py
```

In each window, press **Sample Parameters**, then **Reset Default Parameters**, then **Simulate**.

## Tests

```
uv pip install -r requirements-dev.txt
uv run python -m pytest
uv run python tests/gui_smoke.py
```

The 23 tests run without a screen. With the sample and default values they expect:

| Result | Power |
|---|---|
| ASE tool, signal output | 217.0 mW |
| Reflection tool with reflection (dynamic solver): arriving at the output end / returning to the input | 448.0 / 159.1 mW |
| Reflection tool, signal output without reflection (dynamic solver) | 587.7 mW |

They also check that the two solvers agree there and for a 30 m fiber with enough spatial nodes, that no more
power leaves the fiber than enters it, that bad inputs give a message instead of a crash or a plot, and that the
disagreement warning appears. One test repeats the ASE calculation with the maths library's fallback routines,
where the old SciPy crashed.

`tests/gui_smoke.py` opens both tools on the real display, presses **Simulate** and checks the plot windows, the
sample values, an invalid input, that labels and buttons fit and that the windows are on the screen. It saves
pictures in `gui-smoke/`.

[GitHub Actions](https://github.com/Ramin-RN7/fiber-amplifier-gui-tools/actions) runs the tests on Windows and
Ubuntu and, on Windows, also the window check. Its Windows machine is Windows Server at 100 % display scaling,
not a Windows 11 desktop. macOS has not been tested.

## Limitations

- Results have only been checked in the simulation: the reflection tool's two solvers against each other at the
  sample values and a few others. The ASE tool has no second solver to compare with. Passing the input checks
  does not mean a result is right.
- The dynamic solver needs absorption times node spacing below 1. Otherwise the pump can be lost after the first
  node: a 30 m fiber with the default 180 nodes gave about 0.06 mW signal output instead of 380 mW. The tool now
  refuses such grids and says how many nodes it needs. The library's own reflection example also advises checking
  the node count by running with more.
- Close to that limit the dynamic solver's back-reflected power is about 5 % below the steady-state solver's. For
  30 m it was 110.1 mW with 637 nodes and 115.1 mW with 5000, against 115.8 mW.
- At very high pump power (tens of watts) the dynamic solver can return no numbers. The warning then appears.
- The ASE tool refuses fibers above a length times ion number density of 2e27. A 100 m fiber at 2e25 already needs
  about 2.7 GB of memory. Some inputs within the limit still end with "The calculation failed".
- The window does not respond while a simulation is running, and the window layout has a fixed size.
- Display scaling from 100 % to 200 % was checked on Linux with an emulated setting, not on a real Windows screen.
  On a 1920 x 1080 screen at 175 % or more the input window of the reflection tool can be taller than the screen;
  use 150 % or less there.

## License

Copyright (C) 2022-2026 Ramin Nassiri. Released under the [GNU General Public License v3.0 or later](LICENSE),
the same license as PyFiberAmp's license file.
