import gzip
import json

import pytest

from scripts.generate_api_manifest import write_manifest

pytestmark = pytest.mark.ci


def _manifest(generated, classes=None):
    return {
        "schema": "neqsim-api-manifest/1.0",
        "version": "1.0.0",
        "generated": generated,
        "class_count": 1,
        "classes": classes or {"neqsim.A": {"methods": ["run"]}},
    }


def test_unchanged_content_keeps_file_bytes(tmp_path):
    out = tmp_path / "neqsim_api.json.gz"
    write_manifest(_manifest("2026-01-01T00:00:00+00:00"), out)
    first = out.read_bytes()

    write_manifest(_manifest("2026-06-01T12:00:00+00:00"), out)

    assert out.read_bytes() == first
    with gzip.open(out, "rt", encoding="utf-8") as handle:
        assert json.load(handle)["generated"] == "2026-01-01T00:00:00+00:00"


def test_changed_content_updates_timestamp(tmp_path):
    out = tmp_path / "neqsim_api.json.gz"
    write_manifest(_manifest("2026-01-01T00:00:00+00:00"), out)

    write_manifest(
        _manifest("2026-06-01T12:00:00+00:00", {"neqsim.B": {"methods": []}}), out
    )

    with gzip.open(out, "rt", encoding="utf-8") as handle:
        data = json.load(handle)
    assert data["generated"] == "2026-06-01T12:00:00+00:00"
    assert "neqsim.B" in data["classes"]


def test_plain_json_output(tmp_path):
    out = tmp_path / "neqsim_api.json"
    write_manifest(_manifest("2026-01-01T00:00:00+00:00"), out)
    assert json.loads(out.read_text(encoding="utf-8"))["class_count"] == 1
