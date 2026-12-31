<div align="center">

<img width="100%" src="https://capsule-render.vercel.app/api?type=venom&color=0:000000,50:2563eb,100:22c55e&height=160&section=header&text=NEXUS&fontSize=52&fontColor=ffffff&animation=twinkling&fontAlignY=42&desc=Network%20Guardian%20%E2%80%94%20Know%20Every%20Device%20On%20Your%20Network&descAlignY=68&descSize=15&descColor=8fd19e" />

<img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white"/>
<img src="https://img.shields.io/badge/Scapy-2563eb?style=for-the-badge"/>
<img src="https://img.shields.io/badge/Telegram-26A5E4?style=for-the-badge&logo=telegram&logoColor=white"/>
<img src="https://img.shields.io/badge/Rich%20TUI-dc2626?style=for-the-badge"/>

</div>

## What it does

Nexus watches every device connected to your network. It scans continuously, keeps a registry of everything it's seen before, and the moment a device it **doesn't recognize** shows up — a phone that isn't yours, a laptop that shouldn't be there, anything — it flags it live in a terminal dashboard and pings you on Telegram.

This is the same core idea behind rogue-device detection in real network security tooling, just built from scratch and small enough to actually read end to end.

## Features

- **ARP-based discovery** — periodically scans your local subnet with [Scapy](https://scapy.net/) and collects the IP/MAC address of every device that answers
- **Known-device registry** — devices are remembered by MAC address in `known_devices.json`, with first-seen / last-seen timestamps and an editable label
- **New-device alerts** — a device that is not in the registry yet triggers a terminal alert and, optionally, a Telegram message with its IP, MAC, and the time it was seen
- **Live terminal dashboard** — a [Rich](https://github.com/Textualize/rich) table of all known devices, refreshed after every scan
- **Small and readable** — five short Python modules (`scanner`, `registry`, `dashboard`, `notifier`, `config`), no database, no web server

## See it in action

<div align="center">
<img src="demo.svg" width="640"/>
</div>

<p align="center"><i>Illustration of the dashboard (not a screenshot) — known devices sit in the table, and a newly seen device triggers an alert</i></p>

## How it works

```
┌───────────────┐      ┌────────────────────┐      ┌───────────────────┐
│  ARP Scan     │────▶ │  Registry Diff     │────▶│  Live Dashboard   │
│  (scapy)      │      │  (known_devices    │      │  (rich TUI)       │
│               │      │   .json)           │      │                   │
└───────────────┘      └────────────────────┘      └───────────────────┘
                                │
                                ▼
                     ┌────────────────────┐
                     │  New device found? │
                     │  → Telegram alert  │
                     └────────────────────┘
```

1. Every `SCAN_INTERVAL_SECONDS`, Nexus sends an ARP broadcast across your subnet and collects every device that answers
2. Each device's MAC address gets checked against `known_devices.json` — the local registry of everything seen before
3. Anything new gets added to the registry, shown on the dashboard, printed as an alert in the terminal, and pushed to Telegram (if configured)
4. Devices already known just get their `last_seen` timestamp updated, quietly, no alert

MAC addresses are the anchor here, not IPs — IPs shift around with DHCP, MACs (mostly) don't.

## Setup

```bash
git clone https://github.com/Amirzamani1l/Nexus.git
cd Nexus
pip install -r requirements.txt
```

ARP scanning needs raw socket access, so it has to run with elevated privileges:

```bash
sudo python main.py        # Linux / macOS
```

On Windows, install [Npcap](https://npcap.com/) first (scapy needs it for packet-level access), then run your terminal as Administrator.

Set your Telegram bot token and chat id as environment variables if you want alerts:

```bash
export TELEGRAM_BOT_TOKEN="your_bot_token"
export TELEGRAM_CHAT_ID="your_chat_id"
```

Don't have a bot yet? Message [@BotFather](https://t.me/BotFather) on Telegram, run `/newbot`, done in under a minute.

## Run

```bash
sudo python main.py
```

Press `Ctrl+C` to stop. The dashboard redraws itself on every scan cycle.

## Configuration

| Setting | Where | What it controls |
|---|---|---|
| `NETWORK_RANGE` | environment variable | subnet to scan, e.g. `192.168.1.0/24` — leave unset to auto-detect (assumes a `/24` network) |
| `TELEGRAM_BOT_TOKEN` | environment variable | Telegram bot token for alerts — leave unset to disable Telegram |
| `TELEGRAM_CHAT_ID` | environment variable | chat that receives the alerts |
| `SCAN_INTERVAL_SECONDS` | `config.py` (default `20`) | how often Nexus re-scans the network |
| `KNOWN_DEVICES_FILE` | `config.py` (default `known_devices.json`) | where the device registry gets saved |

## Project structure

```
nexus/
├── main.py            entry point, scan loop
├── scanner.py          ARP scanning logic
├── registry.py         known-device tracking + diffing
├── dashboard.py         live terminal UI
├── notifier.py          Telegram alerts
└── config.py            settings
```

## Limitations & notes

- Only sees devices on the same local subnet — it can't see across VLANs or through a router into another network
- The first scan will flag *every* device as "new" since the registry starts empty — that's expected, not a bug
- Renaming a device is manual for now: open `known_devices.json` and edit the `"label"` field for any MAC you recognize
- Devices that don't answer ARP requests won't be seen, and devices are never removed from the registry when they go offline — `last_seen` is how you tell whether one is still around
- Phones and laptops that randomize their MAC address per network can show up as a "new" device more than once
- Only scan networks you own or have permission to monitor
- Runs great on a Raspberry Pi sitting on your network 24/7, which is honestly the best way to use it

## Contributing

Bug reports, ideas, and pull requests are welcome — see [CONTRIBUTING.md](CONTRIBUTING.md).

## License

[MIT](LICENSE)

---

If Nexus helps you keep an eye on your network, a ⭐ on the repo is appreciated — it helps other people find the project.
