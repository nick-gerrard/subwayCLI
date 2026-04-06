from rich.console import Console
from rich.table import Table

from datetime import datetime

console = Console()

def format_arrivals(line: str, station: str, arrivals: list, direction: str, limit: int):
    timestamps = []

    for arrival in arrivals:
        timestamp = datetime.fromtimestamp(arrival)
        delta = timestamp - datetime.now()
        mins = int(delta.total_seconds() / 60)
        mins_string = "arriving" if mins < 1 else f"{mins} min"
        timestamps.append((timestamp.strftime("%H:%M"), mins_string))

    table = Table(title=f"{line} Train - {station} ({direction})")
    table.add_column("Arrives", style="cyan")
    table.add_column("Minutes Away", style="green")
    for t in timestamps[:limit]:
        table.add_row(t[0], t[1])

    console.print(table)


    

