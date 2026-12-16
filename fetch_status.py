import json
from datetime import datetime, timezone
from pathlib import Path

import requests

STATION_STATUS_URL = "https://gbfs.lyft.com/gbfs/1.1/bos/en/station_status.json"
MY_STATIONS = ["f834ec42-0de8-11e7-991c-3863bb43a7d0", "f83473ea-0de8-11e7-991c-3863bb43a7d0", "f8346b6f-0de8-11e7-991c-3863bb43a7d0"]
DATA_DIR = Path("data")


def fetch_station_status():
    """Download the current station_status feed and return it as a dict."""
    response = requests.get(STATION_STATUS_URL, timeout=10)
    response.raise_for_status()
    return response.json()


def save_snapshot(feed):
    """Save the raw feed to data/ with a UTC timestamp in the file name."""
    DATA_DIR.mkdir(exist_ok=True)
    stamp = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H-%M-%SZ")
    path = DATA_DIR / f"station_status_{stamp}.json"
    path.write_text(json.dumps(feed))
    return path


def show_my_stations(feed):
    """Print bikes and docks available at the stations I picked."""
    for station in feed["data"]["stations"]:
        if station["station_id"] in MY_STATIONS:
            print(f'{station["station_id"]}: '
                  f'{station["num_bikes_available"]} bikes, '
                  f'{station["num_docks_available"]} docks')


def main():
    """Fetch one snapshot, save it, and print a short summary."""
    feed = fetch_station_status()
    path = save_snapshot(feed)
    print(f'Saved {len(feed["data"]["stations"])} stations to {path}')
    show_my_stations(feed)


if __name__ == "__main__":
    main()