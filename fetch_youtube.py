import boto3
import json
import os
from datetime import datetime
from googleapiclient.discovery import build

# API Keys
YOUTUBE_API_KEY = "AIzaSyCxkge8zE_sYN6u0qCiy2_UTvMDtF0k0C8"
S3_BUCKET = "youtube-pipeline-aashif"
AWS_REGION = "ap-south-1"

# Connect to YouTube API
youtube = build("youtube", "v3", developerKey=YOUTUBE_API_KEY)

# Connect to S3
s3 = boto3.client("s3", region_name=AWS_REGION)

def fetch_trending_videos():
    print("📺 Fetching trending videos from YouTube...")
    
    request = youtube.videos().list(
        part="snippet,statistics",
        chart="mostPopular",
        regionCode="IN",
        maxResults=50
    )
    response = request.execute()
    
    videos = []
    for item in response["items"]:
        video = {
            "video_id": item["id"],
            "title": item["snippet"]["title"],
            "channel": item["snippet"]["channelTitle"],
            "category_id": item["snippet"]["categoryId"],
            "published_at": item["snippet"]["publishedAt"],
            "view_count": int(item["statistics"].get("viewCount", 0)),
            "like_count": int(item["statistics"].get("likeCount", 0)),
            "comment_count": int(item["statistics"].get("commentCount", 0)),
            "fetched_at": datetime.now().isoformat()
        }
        videos.append(video)
    
    return videos

def upload_to_s3(videos):
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"trending_{timestamp}.jsonl"
    
    # Convert to JSON Lines format (one JSON per line)
    jsonl_data = "\n".join([json.dumps(video) for video in videos])
    
    s3.put_object(
        Bucket=S3_BUCKET,
        Key=f"raw2/{filename}",
        Body=jsonl_data,
        ContentType="application/json"
    )
    
    print(f"✅ Uploaded {len(videos)} videos to S3: raw2/{filename}")

# Run pipeline
videos = fetch_trending_videos()
upload_to_s3(videos)
print("🚀 Pipeline complete!")