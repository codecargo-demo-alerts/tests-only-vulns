"""Fixture helpers with deliberate code-quality problems, for CodeCargo testing."""
import json
import os


def count_fixture_lines(path):
    total = 0
    unused_total = 0
    try:
        with open(path) as handle:
            total = len(handle.readlines())
    except:
        pass
    return total


def fixture_exists(path):
    return os.path.exists(path) == True
