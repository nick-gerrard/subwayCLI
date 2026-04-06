# SubwayCLI

A command-line tool for real-time NYC subway arrivals, powered by the MTA's GTFS-Realtime feed.

## Installation

```bash
git clone https://github.com/yourusername/SubwayCLI.git
cd SubwayCLI
python -m venv venv
source venv/bin/activate
pip install -e .
```

## Usage

```bash
subwaycli --station "181st" --line A --uptown
subwaycli --station "penn station" --line 1 --downtown
subwaycli --station "times sq" --line N --uptown --limit 5
```

### Options

| Option | Short | Description |
|--------|-------|-------------|
| `--station` | `-s` | Station name (fuzzy matched) |
| `--line` | `-l` | Subway line (A, 1, N, L, etc.) |
| `--uptown` | `-u` | Uptown / northbound direction |
| `--downtown` | `-d` | Downtown / southbound direction |
| `--limit` | | Max number of arrivals to show (default: 5) |

Station names are fuzzy matched, so typos and abbreviations are handled:

```bash
subwaycli --station "timse sq" --line A -u        # works
subwaycli --station "columbus circle" --line C -d  # works
subwaycli --station "168 street" --line 1 -u       # works
```

## Data

Real-time arrival data is fetched live from the [MTA GTFS-Realtime feeds](https://api-endpoint.mta.info). No API key required.

The `data/stations.json` file is a static mapping of station names to MTA stop IDs, built from the MTA's [static GTFS data](http://web.mta.info/developers/data/nyct/subway/google_transit.zip). To regenerate it:

```bash
python -m subwaycli.stations
```

## Lines Supported

A C E · B D F M · G · J Z · N Q R W · L · 1 2 3 4 5 6 7 S · SI
