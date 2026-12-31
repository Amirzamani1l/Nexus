"""Tests for the known-device registry (no network or root needed)."""

import json

import config
import registry


def use_tmp_registry(tmp_path, monkeypatch):
    path = tmp_path / "known_devices.json"
    monkeypatch.setattr(config, "KNOWN_DEVICES_FILE", str(path))
    return path


def test_load_missing_file_returns_empty(tmp_path, monkeypatch):
    use_tmp_registry(tmp_path, monkeypatch)
    assert registry.load_known_devices() == {}


def test_load_corrupt_file_is_backed_up_not_fatal(tmp_path, monkeypatch):
    path = use_tmp_registry(tmp_path, monkeypatch)
    path.write_text("{ this is not json")
    assert registry.load_known_devices() == {}
    backup = tmp_path / "known_devices.json.bak"
    assert backup.read_text() == "{ this is not json"


def test_load_non_dict_json_returns_empty(tmp_path, monkeypatch):
    path = use_tmp_registry(tmp_path, monkeypatch)
    path.write_text(json.dumps(["not", "a", "registry"]))
    assert registry.load_known_devices() == {}


def test_save_and_load_round_trip(tmp_path, monkeypatch):
    use_tmp_registry(tmp_path, monkeypatch)
    devices = {
        "aa:bb:cc:dd:ee:ff": {
            "ip": "192.168.1.10",
            "first_seen": "2026-12-31T10:00:00",
            "last_seen": "2026-12-31T10:00:00",
            "label": "laptop",
        }
    }
    registry.save_known_devices(devices)
    assert registry.load_known_devices() == devices


def test_diff_flags_new_device_once():
    scan = [{"ip": "192.168.1.10", "mac": "AA:BB:CC:DD:EE:FF"}]
    new, known = registry.diff_devices(scan, {})
    assert len(new) == 1
    assert new[0]["mac"] == "aa:bb:cc:dd:ee:ff"
    assert known["aa:bb:cc:dd:ee:ff"]["label"] == "unnamed device"

    # Same device on the next scan is known: no new alert, IP updated.
    scan2 = [{"ip": "192.168.1.11", "mac": "aa:bb:cc:dd:ee:ff"}]
    new2, known2 = registry.diff_devices(scan2, known)
    assert new2 == []
    assert known2["aa:bb:cc:dd:ee:ff"]["ip"] == "192.168.1.11"


def test_diff_preserves_label_and_first_seen():
    known = {
        "aa:bb:cc:dd:ee:ff": {
            "ip": "192.168.1.10",
            "first_seen": "2026-12-30T09:00:00",
            "last_seen": "2026-12-30T09:00:00",
            "label": "my phone",
        }
    }
    _, updated = registry.diff_devices(
        [{"ip": "192.168.1.12", "mac": "aa:bb:cc:dd:ee:ff"}], known
    )
    entry = updated["aa:bb:cc:dd:ee:ff"]
    assert entry["label"] == "my phone"
    assert entry["first_seen"] == "2026-12-30T09:00:00"


def test_diff_skips_entries_without_mac():
    new, known = registry.diff_devices([{"ip": "192.168.1.10", "mac": ""}], {})
    assert new == []
    assert known == {}
