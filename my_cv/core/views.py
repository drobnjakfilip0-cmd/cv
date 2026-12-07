from django.shortcuts import render


# ---------------------------------------------------------------------------
# VIDEO PROJECTS
# ---------------------------------------------------------------------------
# Nothing is downloaded until the visitor clicks a card: each one renders as a
# lightweight poster image ("facade") and only then loads the real player.
#
# Two ways to add a video — pick per entry:
#
#   "source": "youtube"   -> set "youtube_id" to the 11-char id from the URL
#                            (https://youtu.be/XXXXXXXXXXX  ->  "XXXXXXXXXXX")
#                            Upload the 4K master to YouTube as *Unlisted*.
#                            YouTube re-encodes it into 360p-4K and streams
#                            whatever the visitor's connection can take.
#                            Leave "poster" empty to use YouTube's thumbnail.
#
#   "source": "file"      -> set "src" to a direct .mp4 (or .m3u8) URL, e.g. a
#                            Cloudinary delivery URL, and "poster" to a still.
#                            Export at 1080p, H.264, ~8 Mbps for the web — a 4K
#                            master is far too heavy to serve as a plain file.
#
#   "source": "tiktok"    -> set "tiktok_id" to the long number in the URL
#                            (.../@sapijens7/video/7123456789012345678).
#                            TikTok serves no predictable thumbnail URL, so a
#                            card with no "poster" shows a branded tile instead
#                            of a still; set "poster" to override it.
#
# "meta" is the small line under the title. Leave both ids empty and the card
# renders as a tasteful "Coming soon" tile.
# ---------------------------------------------------------------------------
VIDEO_PROJECTS = [
    {
        "title": "searching for meaning",
        "meta": "4K · Premiere Pro",
        "source": "youtube",
        "youtube_id": "Q7v5ZmaztHI",
        "src": "",
        "poster": "",
    },
    {
        "title": "under the streets of Munich",
        "meta": "4K · Premiere Pro",
        "source": "youtube",
        "youtube_id": "r10VwDJdUgE",
        "src": "",
        "poster": "",
    },
    {
        "title": "solitude",
        "meta": "4K · Premiere Pro",
        "source": "youtube",
        "youtube_id": "RFh9nG1p0Ro",
        "src": "",
        "poster": "",
    },
]


# The three most-watched clips from the TikTok channel. Same click-to-load
# behaviour as above; these render as vertical 9:16 cards.
TIKTOK_HANDLE = "sapijens7"

TIKTOK_PROJECTS = [
    {
        "title": "",
        "meta": "",
        "source": "tiktok",
        "tiktok_id": "7633829243977239829",
        "poster": "",
    },
    {
        "title": "",
        "meta": "",
        "source": "tiktok",
        "tiktok_id": "7634321801778122005",
        "poster": "",
    },
    {
        "title": "",
        "meta": "",
        "source": "tiktok",
        "tiktok_id": "7632851651103116565",
        "poster": "",
    },
]


def _prepare_videos(videos):
    """Fill in derived fields (thumbnail fallback, ready flag) for the template."""
    prepared = []

    for video in videos:
        item = dict(video)
        source = item.get("source", "youtube")
        youtube_id = (item.get("youtube_id") or "").strip()
        src = (item.get("src") or "").strip()

        tiktok_id = (item.get("tiktok_id") or "").strip()

        item["source"] = source
        item["youtube_id"] = youtube_id
        item["tiktok_id"] = tiktok_id
        item["src"] = src

        if source == "youtube":
            item["ready"] = bool(youtube_id)
        elif source == "tiktok":
            item["ready"] = bool(tiktok_id)
        else:
            item["ready"] = bool(src)

        if not item.get("poster") and source == "youtube" and youtube_id:
            item["poster"] = f"https://i.ytimg.com/vi/{youtube_id}/hqdefault.jpg"

        prepared.append(item)

    return prepared


def index(request):
    return render(request, 'core/index.html')


def portfolio(request):
    return render(request, 'core/portfolio.html', {
        'video_projects': _prepare_videos(VIDEO_PROJECTS),
        'tiktok_projects': _prepare_videos(TIKTOK_PROJECTS),
        'tiktok_handle': TIKTOK_HANDLE,
    })
