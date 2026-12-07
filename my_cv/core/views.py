from django.shortcuts import render
from django.templatetags.static import static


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
#                            TikTok serves no predictable thumbnail URL — the
#                            ones on its pages are signed and expire in ~48h —
#                            so the covers are saved under static/core/tiktok/
#                            and named in "poster". Leave "poster" empty and
#                            the card falls back to a branded tile.
#
# "poster" is either a full URL or a path inside the static files, such as
# "core/tiktok/name.jpg" — the latter is run through staticfiles for you.
#
# "views" is optional and becomes the meta line ("99K views"). It is a snapshot
# typed in by hand, not a live figure — TikTok has no public counter API — so
# it drifts as the clip keeps playing. Re-read it off the post now and then.
#
# "meta" is the small line under the title. Leave both ids empty and the card
# renders as a tasteful "Coming soon" tile.
# ---------------------------------------------------------------------------
VIDEO_PROJECTS = [
    {
        "title": "under the streets of Munich",
        "meta": "4K · Premiere Pro",
        "source": "youtube",
        "youtube_id": "r10VwDJdUgE",
        "si": "08TjBVP57QMXC0Z-",
        "src": "",
        "poster": "",
    },
    {
        "title": "searching for meaning",
        "meta": "4K · Premiere Pro",
        "source": "youtube",
        "youtube_id": "Q7v5ZmaztHI",
        "si": "oXsTA5rp8diVW3R2",
        "src": "",
        "poster": "",
    },
    {
        "title": "solitude",
        "meta": "4K · Premiere Pro",
        "source": "youtube",
        "youtube_id": "RFh9nG1p0Ro",
        "si": "JgU-0QujnAnGOyaB",
        "src": "",
        "poster": "",
    },
]


# The three most-watched clips from the TikTok channel. Same click-to-load
# behaviour as above; these render as vertical 9:16 cards.
TIKTOK_HANDLE = "sapijens7"
TIKTOK_NOTE = [
    {"label": "Video generation", "value": "Midjourney"},
    {"label": "Audio generation", "value": "ElevenLabs"},
]

TIKTOK_PROJECTS = [
    {
        "title": "Zmajeva kugla. \U0001F409",
        "views": 99000,
        "source": "tiktok",
        "tiktok_id": "7633829243977239829",
        "poster": "core/tiktok/zmajeva-kugla.jpg",
    },
    {
        "title": "Marik vs Marik. \U0001F4DC",
        "views": 93700,
        "source": "tiktok",
        "tiktok_id": "7634321801778122005",
        "poster": "core/tiktok/marik.jpg",
    },
    {
        "title": "Ita\u010di U\u010diha!",
        "views": 72800,
        "source": "tiktok",
        "tiktok_id": "7632851651103116565",
        "poster": "core/tiktok/itaci.jpg",
    },
]


def _format_views(count):
    """1234 -> '1.2K', 99000 -> '99K', 2400000 -> '2.4M'."""
    for limit, suffix in ((1_000_000, "M"), (1_000, "K")):
        if count >= limit:
            scaled = count / limit
            # drop the decimal when it rounds to a whole number (99.0K -> 99K)
            return f"{scaled:.0f}{suffix}" if abs(scaled - round(scaled)) < 0.05 else f"{scaled:.1f}{suffix}"
    return str(count)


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
        item["si"] = (item.get("si") or "").strip()

        if source == "youtube":
            item["ready"] = bool(youtube_id)
        elif source == "tiktok":
            item["ready"] = bool(tiktok_id)
        else:
            item["ready"] = bool(src)

        poster = (item.get("poster") or "").strip()
        if poster and not poster.startswith(("http://", "https://", "/")):
            # a path inside the static files rather than a remote URL
            poster = static(poster)
        item["poster"] = poster

        if not item["poster"] and source == "youtube" and youtube_id:
            item["poster"] = f"https://i.ytimg.com/vi/{youtube_id}/hqdefault.jpg"

        # shown as a badge over the tile, not in the footer line
        views = item.get("views")
        item["views_label"] = _format_views(views) if views else ""
        item.setdefault("meta", "")

        prepared.append(item)

    return prepared


def index(request):
    return render(request, 'core/index.html')


def portfolio(request):
    return render(request, 'core/portfolio.html', {
        'video_projects': _prepare_videos(VIDEO_PROJECTS),
        'tiktok_projects': _prepare_videos(TIKTOK_PROJECTS),
        'tiktok_handle': TIKTOK_HANDLE,
        'tiktok_note': TIKTOK_NOTE,
    })
