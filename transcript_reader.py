
import os
import json
import html
import urllib.request
import urllib.parse


def get_transcript(video_id):
    api_key = os.getenv("RAPIDAPI_KEY")

    if not api_key:
        print("RapidAPI anahtarı bulunamadı.")
        return None

    host = "youtube-transcript3.p.rapidapi.com"

    params = urllib.parse.urlencode({
        "videoId": video_id
    })

    url = f"https://{host}/api/transcript?{params}"

    headers = {
        "x-rapidapi-key": api_key,
        "x-rapidapi-host": host
    }

    try:
        request = urllib.request.Request(
            url, headers=headers
        )

        with urllib.request.urlopen(
            request, timeout=30
        ) as response:
            data = json.loads(response.read())

        if not data.get("success"):
            print("Altyazı alınamadı.")
            return None

        transcript = data.get("transcript", [])

        text = " ".join(
            html.unescape(item.get("text", ""))
            for item in transcript
        ).strip()

        if len(text) < 100:
            print("Altyazı çok kısa.")
            return None

        print("RapidAPI: Altyazı başarıyla alındı.")
        return text

    except Exception as error:
        print("RapidAPI hatası:", error)
        return None
