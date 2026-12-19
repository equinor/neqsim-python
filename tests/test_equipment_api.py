"""Verify release metadata, overloads and units using the packaged index."""

from pathlib import Path

import jpype
import pytest

from neqsim import equipment_api


def test_heat_rate_docs_without_reflection(monkeypatch):
    def no_reflection(*args):
        pytest.fail("Method documentation must use the packaged index")

    monkeypatch.setattr(jpype, "JClass", no_reflection)
    (rate,) = equipment_api.method_docs("GasTurbinePerformanceMap", "getHeatRate")
    assert "heat rate" in rate["summary"].lower()
    assert [(p["name"], p["unit"]) for p in rate["parameters"]] == [
        ("isoHeatRateKJPerKWh", "kJ/kWh"),
        ("loadFraction", "1"),
        ("ambientTemperatureK", "K"),
    ]
    assert rate["returns"]["unit"] == "kJ/kWh"
    version = equipment_api._index()["version"]
    lib = Path(equipment_api.__file__).parent / "lib"
    assert (lib / f"neqsim-{version}.jar").is_file()


def test_equipment_overloads_and_units():
    docs = equipment_api.method_docs(
        "neqsim.process.equipment.util.Adjuster", "setAdjustedVariable"
    )
    assert {len(d["parameters"]) for d in docs} >= {1, 2, 3}
    (surge,) = equipment_api.method_docs("CompressorChart", "getSurgeFlowAtSpeed")
    assert surge["parameters"][0]["unit"] == "rpm"
    assert surge["returns"]["unit"] == "m3/hr"
    assert equipment_api.method_docs("Compressor", "getAntiSurge")[0]["summary"]
    assert equipment_api.method_docs("Compressor", "missing") == []
    with pytest.raises(ValueError):
        equipment_api.method_docs("MissingClass", "getPower")
