import typer

from subwaycli.stations import find_station, get_stop_id
from subwaycli.gtfs import get_arrivals
from subwaycli.display import format_arrivals

app = typer.Typer()

@app.command()
def main(
    station: str = typer.Option(..., "--station", "-s", help="Station name"),
    line: str = typer.Option(..., "--line", "-l", help="Subway line"),
    uptown: bool = typer.Option(False, "--uptown", "-u", help="Uptown direction"),
    downtown: bool = typer.Option(False, "--downtown", "-d", help="Downtown Direction"),
    limit: int = typer.Option(5, "--limit", help="Limit the output")
):
    found_station = find_station(station)

    if not found_station:
        typer.echo(f"Station not found: {station}")
        raise typer.Exit()

    
    found_stop_id = get_stop_id(found_station, line)
    
    if not found_stop_id:
        typer.echo(f"Line {line} does not stop at {station}")
        raise typer.Exit()

    if uptown:
        direction = "N"
    else:
        direction = "S"
    arrivals = get_arrivals(line, found_stop_id, direction)
    station_name = station

    format_arrivals(line, station, arrivals, direction, limit=5)

if __name__ == "__main__":
    app()