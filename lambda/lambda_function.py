import json
import urllib.request
from datetime import datetime, timezone

import boto3

STATION_STATUS_URL = "https://gbfs.lyft.com/gbfs/1.1/bos/en/station_status.json"
BUCKET_NAME = "bluebikes-raw-uriel-2026"

s3 = boto3.client("s3")


def fetch_station_status():
    """Download the current station_status feed and return it as a dict."""
    with urllib.request.urlopen(STATION_STATUS_URL, timeout=10) as response:
        return json.loads(response.read())


def save_snapshot(feed):
    """Save the raw feed to S3 in a folder for today's date, with a UTC timestamp in the name."""
    now = datetime.now(timezone.utc)
    key = f"raw/station_status/{now:%Y-%m-%d}/station_status_{now:%Y-%m-%dT%H-%M-%SZ}.json"
    s3.put_object(Bucket=BUCKET_NAME, Key=key, Body=json.dumps(feed), ContentType="application/json")
    return key


def lambda_handler(event, context):
    """Entry point AWS calls on each run: fetch one snapshot and save it to S3."""
    feed = fetch_station_status()
    key = save_snapshot(feed)
    count = len(feed["data"]["stations"])
    print(f"Saved {count} stations to s3://{BUCKET_NAME}/{key}")
    return {"stations": count, "key": key}