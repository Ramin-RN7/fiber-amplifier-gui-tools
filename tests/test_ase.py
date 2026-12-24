import os
import subprocess
import sys

import matplotlib.pyplot as plt
import pytest


@pytest.fixture
def ase(load_tool):
    return load_tool("PowerEvolutionASE")


def test_sample_values_give_the_expected_outputs(ase):
    ase.run()
    assert ase.warnings == []
    assert len(plt.get_fignums()) == 2
    channels = ase.results[0].make_result_dict()  # channel 0 is the signal, the first one added
    assert ase.output_mw(0, 0) == pytest.approx(217.0, abs=0.5)
    # A passive check: more light cannot leave the fibre than the 2 mW signal and 300 mW pump put in.
    assert sum(channel["output_power"] for channel in channels.values()) <= 0.302


def test_sample_values_survive_the_fallback_maths_kernels():
    """On processors it does not recognise, such as AMD Zen 5, SciPy's OpenBLAS falls back to old "Barcelona"
    routines, and SciPy 1.9.3 crashed there. Repeat the test above with those routines forced on any PC."""
    test = f"{__file__}::test_sample_values_give_the_expected_outputs"
    run = subprocess.run([sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider", test],
                         env={**os.environ, "OPENBLAS_CORETYPE": "Barcelona"}, capture_output=True, text=True)
    assert run.returncode == 0, run.stdout[-500:] + run.stderr[-1500:]


@pytest.mark.parametrize("field, value, message", [
    ("lengthofFiber", "", "Empty"),
    ("lengthofFiber", "-1", "> 0"),
    ("coreRadius", "abc", "Only Be a Number"),
    ("coreNA", "nan", "finite"),
    ("ionNumberDensity", "1e26", "above 9e25"),
    ("forwardsignalwavelength", "1550e-9", "885e-9"),
    ("aseshortestwavelength", "1090e-9", "must be smaller"),
    ("lengthofFiber", "1000", "too long"),
])
def test_bad_input_is_refused_before_calculating(ase, field, value, message):
    ase.run(**{field: value})
    assert len(ase.warnings) == 1 and message in ase.warnings[0]
    assert ase.results == []
    assert plt.get_fignums() == []


def test_solver_failure_is_reported_instead_of_closing_the_program(ase):
    ase.run(coreRadius="3")
    assert len(ase.warnings) == 1 and "calculation failed" in ase.warnings[0]
