"""Hydrate structure selection for the Python shortcut (EvenSol/NeqSim-Colab#429)."""

import pytest

from neqsim import jneqsim
from neqsim.thermo import fluid, hydt


@pytest.mark.parametrize(
    "composition, pressure, controlling_structure",
    [
        ({"methane": 90.0}, 76.0, "sI"),
        ({"methane": 95.0, "propane": 5.0}, 45.0, "sII"),
        ({"methane": 95.0, "propane": 5.0}, 50.0, "sII"),
        ({"methane": 95.0, "propane": 5.0}, 55.0, "sII"),
        (
            {
                "nitrogen": 1.5,
                "CO2": 2.5,
                "methane": 95.0,
                "ethane": 5.0,
                "propane": 2.5,
                "i-butane": 1.25,
                "n-butane": 1.25,
            },
            150.0,
            "sII",
        ),
    ],
)
def test_hydt_uses_controlling_structure(composition, pressure, controlling_structure):
    def feed():
        system = fluid("cpa")
        for name, amount in composition.items():
            system.addComponent(name, amount)
        system.addComponent("water", 10.0)
        system.setMixingRule(10)
        system.setTemperature(280.0, "K")
        system.setPressure(pressure, "bara")
        return system

    reference = feed()
    reference.setHydrateCheck(True)
    ops = jneqsim.thermodynamicoperations.ThermodynamicOperations(reference)
    result = ops.hydrateFormationTemperatureWithDiagnostics()
    assert result.isConverged()
    assert abs(result.getHydrateResidual()) < 1e-6
    assert abs(result.getFluidFugacityResidual()) < 1e-6
    assert abs(result.getComponentBalanceResidual()) < 1e-10
    assert str(result.getHydrateStructureName()) == controlling_structure

    # Each calculation changes the fluid temperature. Start from the same inlet.
    system = feed()
    onset = hydt(system)
    assert system.getHydrateCheck()
    assert onset == pytest.approx(system.getTemperature("K"), abs=1e-6)
    assert onset == pytest.approx(reference.getTemperature("K"), abs=1e-4)
    assert hydt(feed(), type=None) == pytest.approx(onset, abs=1e-4)
    structure_i = hydt(feed(), 1)
    structure_ii = hydt(feed(), type=2)
    for selection, selected_onset in [(1, structure_i), (2, structure_ii)]:
        explicit_reference = feed()
        explicit_reference.setHydrateCheck(True)
        explicit_ops = jneqsim.thermodynamicoperations.ThermodynamicOperations(
            explicit_reference
        )
        explicit_ops.hydrateFormationTemperature(selection)
        assert selected_onset == pytest.approx(
            explicit_reference.getTemperature("K"), abs=1e-4
        )
    assert onset == pytest.approx(max(structure_i, structure_ii), abs=1e-3)
    if controlling_structure == "sII":
        assert structure_ii > structure_i + 5.0
    else:
        assert structure_i > structure_ii
