import matplotlib.pyplot as plt
import pytest


@pytest.fixture
def reflection(load_tool):
    return load_tool("PowerEvolutionReflection")


def test_sample_values_give_the_expected_outputs(reflection):
    reflection.run()
    assert reflection.warnings == []
    assert len(plt.get_fignums()) == 3
    # Runs: 0 = dynamic with back-reflection, 1 = dynamic without, 2 = steady state with.
    forward = reflection.output_mw(0, "amplified_signal")
    backward = reflection.output_mw(0, "backreflection")
    assert forward == pytest.approx(448.0, abs=1)
    assert backward == pytest.approx(159.1, abs=1)
    assert reflection.output_mw(1, 1) == pytest.approx(587.7, abs=1)  # unnamed: channel 1 is the signal
    # The two solvers agree at these values.
    assert reflection.output_mw(2, "amplified_signal") == pytest.approx(forward, rel=0.05)
    assert reflection.output_mw(2, "backreflection") == pytest.approx(backward, rel=0.05)
    # A passive check: less light leaves the fibre than the 600 mW pump and 50 mW signal put in.
    assert forward * (1 - 0.04) + backward < 650


def test_warns_when_the_two_solvers_disagree(reflection):
    reflection.run(TimeSteps="100")  # far too few steps for the dynamic solver to settle
    assert len(reflection.warnings) == 1 and "solvers disagree" in reflection.warnings[0]


@pytest.mark.parametrize("field, value, message", [
    ("lengthofFiber", "0", "> 0"),
    ("PumpPower", "abc", "Only Be Numbers"),
    ("PumpPower", "inf", "finite"),
    ("SignalWaveLength", "1550e-9", "885e-9"),
    ("EndReflectanceWithoutAngle", "4", "above 1"),
    ("SpatialNodes", "1", "from 10 to 5000"),
    ("TimeSteps", "3e5", "whole number"),
    ("lengthofFiber", "300", "too long"),
])
def test_bad_input_is_refused_before_calculating(reflection, field, value, message):
    reflection.run(**{field: value})
    assert len(reflection.warnings) == 1 and message in reflection.warnings[0]
    assert reflection.results == []
    assert plt.get_fignums() == []


def test_refuses_a_grid_too_coarse_for_the_dynamic_solver(reflection):
    reflection.run(lengthofFiber="30")  # 180 nodes over 30 m: the pump would be lost after the first node
    assert len(reflection.warnings) == 1 and "at least 637" in reflection.warnings[0]
    assert reflection.results == []
    assert plt.get_fignums() == []


def test_long_fibre_with_enough_nodes_matches_the_steady_state_solver(reflection):
    reflection.run(lengthofFiber="30", SpatialNodes="637")
    assert reflection.warnings == []
    steady = reflection.output_mw(2, "amplified_signal")
    assert reflection.output_mw(0, "amplified_signal") == pytest.approx(steady, rel=0.01)
    assert reflection.output_mw(0, "backreflection") == pytest.approx(
        reflection.output_mw(2, "backreflection"), rel=0.06)
