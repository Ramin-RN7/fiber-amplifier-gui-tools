# Fiber amplifier GUI tools

Two small desktop programs (Python and PyQt5) for simulating a core-pumped ytterbium-doped fiber amplifier.
I wrote them on my own in 2022, during a lab internship at OTH Regensburg. The physics is calculated by the
open-source library [PyFiberAmp](https://github.com/Jomiri/pyfiberamp); my part is the program around it.

These are simulations only. None of the results have been compared with a measurement on real hardware.

## The two tools

**PowerEvolutionASE** shows how signal and pump power change along the fiber, how much of the ytterbium is
excited, and the forward and backward amplified spontaneous emission (ASE) spectra (steady-state solver).

![Input window of PowerEvolutionASE](docs/ase-window.png)
![Power along the fiber for the sample values](docs/ase-power.png)

**PowerEvolutionReflection** shows what happens when the fiber end is not angle-cleaved, so part of the signal
is reflected back into the amplifier. It runs the dynamic solver with and without the reflection, then the
steady-state solver with the reflection, so the two methods can be compared.

![Input window of PowerEvolutionReflection](docs/reflection-window.png)
![Amplifier with end reflection for the sample values](docs/reflection-with.png)

## What is mine and what is the library's

- **PyFiberAmp:** the fiber model, the spectra data, both solvers and the plots.
- **PyFiberAmp's examples:** the simulation set-up and sample values of the ASE tool follow the example in the
  library's README. The reflection tool follows the notebook *Dynamic example 3 - Amplifier with end
  reflection*, and part of its "Information" text comes from that notebook. The first sentence of the "About"
  text comes from the library's README.
- **My work (2022):** the two graphical interfaces, the input fields with sample and default values, the input
  error handling, the help buttons, and showing the reflection results next to each other. I sent the code to
  the author of PyFiberAmp and adjusted the program after his feedback.

## Changes made in 2026 (AI-assisted)

Before publishing, I updated the tools with AI assistance. Each change is in a separate commit.

- Replaced the bundled pictures with Qt's standard icons, rewrote the help texts and fixed typos.
- Corrected the background loss unit: PyFiberAmp expects 1/m, not dB/km.
- Added checks for values that crashed the program, and a message when a calculation fails.
- Added a warning when the two solvers disagree in the reflection tool.
- Fixed two display problems: plot windows closing right after opening, and cut-off labels. Named the plot
  windows.
- Added the tests, the requirements files and this README.

The [first commit](https://github.com/Ramin-RN7/fiber-amplifier-gui-tools/commit/1e820d693c9f378a8a3f8a6f414a40e16f607bbd)
holds the 2022 program files. They differ from my originals in one way: three help
texts that I had copied from websites are replaced by a placeholder. The pictures, the Word copies of the code
and my internship report are not part of this repository. That commit is kept for comparison; with the library
versions below, its plot windows close right after opening.

## Install and run

You need Git, Python 3.10 (newer versions cannot load the library's data files) and, for the commands below,
[uv](https://docs.astral.sh/uv/).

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
```

The 18 tests run without a screen. With the sample and default values they expect:

| Result | Power |
|---|---|
| ASE tool, signal output | 217.0 mW |
| Reflection tool, forward / backward output with reflection (dynamic solver) | 448.0 / 159.1 mW |
| Reflection tool, signal output without reflection (dynamic solver) | 587.7 mW |

They also check that the steady-state solver agrees with the dynamic one within 5 % at these values, that no
more power leaves the fiber than enters it, that bad inputs give a message instead of a crash or a plot, and
that the disagreement warning appears.

Tested on Ubuntu 24.04 with Python 3.10 on a virtual display. The pinned packages also resolve for Windows and
macOS, but I have not run the tests there.

## Limitations

- Only the sample and default values have been checked. Passing the input checks does not mean a result is
  right.
- For some inputs the two solvers disagree widely (for example a 30 m fiber). The reflection tool then warns;
  I have not established which solver is right there. The ASE tool has no second solver to compare with.
- The window does not respond while a simulation is running, and very long fibers (for example 1000 m) may not
  finish.
- The window layout has a fixed size.

## License

Copyright (C) 2022-2026 Ramin Nassiri. Released under the [GNU General Public License v3.0 or later](LICENSE),
the same license as PyFiberAmp's license file.
