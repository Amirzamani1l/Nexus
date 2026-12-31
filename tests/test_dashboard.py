"""Tests for the terminal dashboard table builder."""

import dashboard


def test_build_table_with_known_device():
    devices = {
        "aa:bb:cc:dd:ee:ff": {
            "ip": "192.168.1.10",
            "first_seen": "2026-12-31T10:00:00",
            "last_seen": "2026-12-31T10:05:00",
            "label": "laptop",
        }
    }
    panel = dashboard.build_table(devices, "10:05:00")
    assert panel is not None


def test_build_table_tolerates_incomplete_entries():
    # Entries edited by hand in known_devices.json may miss fields.
    devices = {"aa:bb:cc:dd:ee:ff": {"ip": "192.168.1.10"}}
    panel = dashboard.build_table(devices, "10:05:00")
    assert panel is not None


def test_build_table_empty_registry():
    assert dashboard.build_table({}, "10:05:00") is not None
