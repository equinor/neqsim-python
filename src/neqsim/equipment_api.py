"""Offline, overload-aware companion to neqsim.discovery for process equipment."""

import gzip
import json
from copy import deepcopy
from functools import cache
from pathlib import Path


@cache
def _index() -> dict:
    path = Path(__file__).parent / "data" / "equipment_api.json.gz"
    with gzip.open(path, "rt", encoding="utf-8") as file:
        return json.load(file)


def method_docs(class_name: str, method_name: str) -> list[dict]:
    """Look up public equipment overloads in the bundled release, without reflection.

    Use a simple or fully qualified class name. Each result includes ordered
    parameters, return details and a Javadoc summary. Unit ``"1"`` denotes a
    fraction; ``None`` means no unique unit was identified. An unknown method
    returns an empty list; an unknown or ambiguous class raises ValueError.
    """
    api = _index()
    classes = api["classes"]
    if class_name not in classes:
        matches = [n for n in classes if n.rsplit(".", 1)[-1] == class_name]
        if len(matches) != 1:
            raise ValueError(f"Unknown or ambiguous equipment class: {class_name}")
        class_name = matches[0]
    return [
        deepcopy(method)
        for i in classes[class_name]
        if (method := api["methods"][i])["name"] == method_name
    ]
