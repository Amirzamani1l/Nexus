from rich.console import Console
from rich.table import Table
from rich.live import Live
from rich.panel import Panel

console = Console()


def build_table(known_devices, last_scan_time):
    table = Table(title=f"Nexus — Network Guardian  (last scan: {last_scan_time})", expand=True)
    table.add_column("MAC Address", style="cyan")
    table.add_column("IP", style="green")
    table.add_column("Label", style="white")
    table.add_column("First Seen", style="dim")
    table.add_column("Last Seen", style="dim")

    def last_seen(item):
        info = item[1]
        return info.get("last_seen", "") if isinstance(info, dict) else ""

    for mac, info in sorted(known_devices.items(), key=last_seen, reverse=True):
        if not isinstance(info, dict):
            info = {}
        table.add_row(
            mac,
            str(info.get("ip", "")),
            str(info.get("label", "unnamed device")),
            str(info.get("first_seen", "")),
            str(info.get("last_seen", "")),
        )

    return Panel(table, border_style="green")


def render_once(known_devices, last_scan_time):
    console.clear()
    console.print(build_table(known_devices, last_scan_time))
