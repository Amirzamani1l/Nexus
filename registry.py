import json
import os
import tempfile
from datetime import datetime

import config


def load_known_devices():
    """Load the registry, returning {} if it is missing or unreadable.

    A corrupt registry file is moved aside to ``<file>.bak`` instead of
    crashing Nexus on startup, so the original data is preserved for
    manual recovery and a fresh registry can be built.
    """
    if not os.path.exists(config.KNOWN_DEVICES_FILE):
        return {}

    try:
        with open(config.KNOWN_DEVICES_FILE, "r") as f:
            devices = json.load(f)
    except (json.JSONDecodeError, OSError) as e:
        backup = config.KNOWN_DEVICES_FILE + ".bak"
        print(f"[registry] could not read {config.KNOWN_DEVICES_FILE} ({e}); "
              f"moving it to {backup} and starting with an empty registry")
        try:
            os.replace(config.KNOWN_DEVICES_FILE, backup)
        except OSError:
            pass
        return {}

    if not isinstance(devices, dict):
        print(f"[registry] {config.KNOWN_DEVICES_FILE} does not contain a "
              "device registry; starting with an empty registry")
        return {}

    # Drop malformed entries rather than crashing later in the dashboard.
    return {mac: info for mac, info in devices.items() if isinstance(info, dict)}


def save_known_devices(devices):
    """Save the registry atomically (write to a temp file, then replace).

    This avoids leaving a half-written JSON file behind if Nexus is
    stopped in the middle of a save.
    """
    directory = os.path.dirname(os.path.abspath(config.KNOWN_DEVICES_FILE))
    fd, tmp_path = tempfile.mkstemp(dir=directory, prefix=".known_devices.",
                                    suffix=".tmp")
    try:
        with os.fdopen(fd, "w") as f:
            json.dump(devices, f, indent=2)
        os.replace(tmp_path, config.KNOWN_DEVICES_FILE)
    except BaseException:
        try:
            os.unlink(tmp_path)
        except OSError:
            pass
        raise


def diff_devices(current_scan, known_devices):
    """returns (new_devices, updated_registry)"""
    new_devices = []
    now = datetime.now().isoformat(timespec="seconds")

    for device in current_scan:
        mac = str(device.get("mac", "")).strip().lower()
        if not mac:
            continue

        entry = known_devices.get(mac)
        if not isinstance(entry, dict):
            new_devices.append({"ip": device.get("ip", ""), "mac": mac})
            known_devices[mac] = {
                "ip": device.get("ip", ""),
                "first_seen": now,
                "last_seen": now,
                "label": "unnamed device",
            }
        else:
            entry["ip"] = device.get("ip", entry.get("ip", ""))
            entry.setdefault("first_seen", now)
            entry.setdefault("label", "unnamed device")
            entry["last_seen"] = now

    return new_devices, known_devices
