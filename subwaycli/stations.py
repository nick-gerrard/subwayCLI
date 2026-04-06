import csv
import json
import os
import re
from subwaycli.constants import INPUT_CONTRACTIONS, STOP_PREFIX_LINES


def create_station_map_json() -> None:
    output_path = "data/stations.json"
    if os.path.exists(output_path) and os.path.getsize(output_path) > 2:
        return

    station_map = {}

    with open("data/subway/stops.txt") as f:
        reader = csv.DictReader(f)
        for row in reader:
            station_name = row['stop_name']
            station_code = row['stop_id']
            if not row['parent_station']:
                station_map.setdefault(station_name, []).append(station_code)

        with open(output_path, "w") as f:
            json.dump(station_map, f, indent=2)

def levenshtein_dist(base: str, target: str) -> float:
    # Catching edge case of empty strings
    if not base and not target:
        return 0.0


    # Generating the grid to work out the distance
    rows = len(base) + 1
    cols = len(target) + 1
    grid = [[0] * cols for _ in range(rows)]

    # Setting the index markers on the grid
    for i in range(rows):
        grid[i][0] = i
    
    for j in range(cols):
        grid[0][j] = j

    # Computing the distance:
    # If the chararchters match, add the existing diag value to the grid
    # If they don't match, find the minimum between addition (above value), deletion (left value), or substitution (diagonal value) + 1
    # Return the bottom right cell - that's the levenshtein distance 
    for i in range(1, rows):
        for j in range(1, cols):
            diag = grid[i-1][j-1]
            left = grid[i][j-1]
            above = grid[i-1][j]

            if base[i-1] == target[j-1]:
                grid[i][j] = diag

            else:
                grid[i][j] = 1 + min(
                    diag, left, above
                )
    # Returning a normalized value based on the length of strings
    return grid[-1][-1] / max(len(base), len(target))

def _normalize_name(text: str) -> str:
    text = text.lower()
    text = " ".join(text.split())

    for full, abbr in INPUT_CONTRACTIONS.items():
        text = re.sub(r'\b' + full + r'\b', abbr, text)
    text = text.strip()
    return text

def _normalize_key(text: str) -> str:
    text = text.lower()
    text = " ".join(text.split())
    text = text.strip()
    return text

def get_stop_id(stop_ids: list, line: str) -> str | None:
    for stop in stop_ids:
        if stop[0] in STOP_PREFIX_LINES:
            if line.upper() in STOP_PREFIX_LINES[stop[0]]:
                return stop
    return None

def find_station(input_str: str) -> list | None:

    with open ("data/stations.json") as f:
        stations = json.load(f)
    current_best_stop = []
    input_str = _normalize_name(input_str)
    
    for station in stations:
        normalized_station = _normalize_key(station)
        dist = levenshtein_dist(input_str, normalized_station)
        if not current_best_stop:
            current_best_stop = [station, dist]
        else:
            if dist < current_best_stop[1]:
                current_best_stop = [station, dist]

    if current_best_stop[1] > 0.5:
        return None
    
    return stations[current_best_stop[0]]
        

if __name__ == "__main__":
    create_station_map_json()

    tests = ["181st", "penn station", "columbus circle", "timse square", "atlntic ave"]
    for query in tests:
        result = find_station(query)
        print(f"{query!r:25} -> {result}")

    print()
    stop_id_tests = [
        (["111", "A06"], "A"),
        (["111", "A06"], "1"),
        (["128", "A28"], "2"),
        (["128", "A28"], "C"),
    ]
    for stop_ids, line in stop_id_tests:
        result = get_stop_id(stop_ids, line)
        print(f"get_stop_id({stop_ids}, {line!r}) -> {result!r}")