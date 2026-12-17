# bluebikes-dock-forecaster

Bluebikes Dock Forecaster is a program to predict whether a Bluebikes station near you will have a bike within the next 30-60 minutes. This project is in progress.

## How it works (so far)
- An EventBridge schedule triggers an AWS Lambda function every 5 minutes.
- The function downloads the Bluebikes GBFS station_status feed and saves the raw
  snapshot to S3 at raw/station_status/YYYY-MM-DD/.
- The function's IAM role can only upload into that one folder (see iam/).