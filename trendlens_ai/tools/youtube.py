import os
from typing import List
from googleapiclient.discovery import build

def fetch_youtube_trends(query: str) -> str:
    """
    Fetch top 3 YouTube videos for a topic, formatted as Markdown links.
    Args:
        query (str): Topic to search for (e.g., "AI news", "RAG tutorial").
    Returns:
        str: 3 markdown links to videos, or a friendly error message.
    """
    api_key = os.getenv("YOUTUBE_API_KEY")
    if not api_key:
        return "⚠️ YOUTUBE_API_KEY is missing in your .env."

    try:
        service = build("youtube", "v3", developerKey=api_key)
        request = service.search().list(
            q=query,
            part="snippet",
            type="video",
            maxResults=3,
            order="viewCount",
            safeSearch="none",
        )
        response = request.execute()
        items: List[dict] = response.get("items", [])
        if not items:
            return "No trending videos found."

        lines = []
        for item in items:
            title = item["snippet"]["title"]
            vid = item["id"]["videoId"]
            lines.append(f"🎥 [{title}](https://www.youtube.com/watch?v={vid})")
        return "\n".join(lines)

    except Exception as e:
        return f"⚠️ YouTube API error: {e}"
