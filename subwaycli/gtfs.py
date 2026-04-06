import requests
from google.transit import gtfs_realtime_pb2
from subwaycli.constants import FEED_URLS

def fetch_feed(line: str):
    if line.upper() not in FEED_URLS:
        raise ValueError(f"Unknown line: {line}")
    url = FEED_URLS[line.upper()]
    response = requests.get(url)
    response.raise_for_status()
    feed = gtfs_realtime_pb2.FeedMessage()
    feed.ParseFromString(response.content)
    return feed

def get_arrivals(line: str, stop_id: str, direction: str) -> list:
    feed = fetch_feed(line)

    arrivals = []

    for entity in feed.entity:
        if entity.HasField("trip_update"):
            if entity.trip_update.trip.route_id == line.upper():
                for val in entity.trip_update.stop_time_update:
                    if val.stop_id == (stop_id + direction):
                        if val.arrival.time == 0:
                            arrivals.append(val.departure.time)
                        else:
                            arrivals.append(val.arrival.time)

    return sorted(arrivals)



