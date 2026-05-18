# YouTube Trending Data Lake on AWS ☁️🎬

## Project Overview
A cloud-based data lake pipeline that fetches real YouTube 
trending data from India, stores it in AWS S3, catalogues 
it using AWS Glue and queries it using AWS Athena — 
all visualized in Google Looker Studio.

## Tech Stack
- Python (boto3, google-api-python-client)
- YouTube Data API v3
- AWS S3 (Data Lake Storage)
- AWS Glue (Data Cataloging)
- AWS Athena (Serverless SQL Queries)
- Google Looker Studio (Dashboard)

## Pipeline Flow
YouTube API → Python → AWS S3 → AWS Glue → Athena → Dashboard

## Key Insights
- Techno Gamerz — 12.9M views (Gaming dominates!)
- Star Studios — 12M views (Welcome to the Jungle)
- Sun TV — 7.5M views (DC Trailer trending)
- Anirudh Ravichander in top 5 engagement ratio

## AWS Architecture
- S3 bucket: Raw JSON data storage
- Glue Crawler: Auto-discovers schema
- Athena: Serverless SQL on S3 data
- Zero server management — fully serverless!