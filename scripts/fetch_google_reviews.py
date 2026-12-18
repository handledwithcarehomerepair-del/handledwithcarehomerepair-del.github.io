"""Copies the 5-star reviews from the Google Business Profile into
_data/google_reviews.json, which the Reviews section on the site reads.

Run by .github/workflows/google-reviews.yml. Needs two repository secrets:
  GOOGLE_PLACES_API_KEY  a Google Maps Platform key with "Places API (New)" on
  GOOGLE_PLACE_ID        the business's Place ID (starts with ChIJ...)
Google's Places API gives back up to 5 reviews per call (the ones Google picks
as most relevant). Reviews already saved here are kept, so the list grows over
time instead of being replaced.
"""
import json
import os
import sys
import urllib.request
from datetime import datetime, timezone

OUT = "_data/google_reviews.json"
KEEP = 12  # most reviews to keep on the site

key = os.environ.get("GOOGLE_PLACES_API_KEY", "").strip()
place = os.environ.get("GOOGLE_PLACE_ID", "").strip()
if not key or not place:
    print("GOOGLE_PLACES_API_KEY or GOOGLE_PLACE_ID is not set; nothing to do.")
    sys.exit(0)

req = urllib.request.Request(
    f"https://places.googleapis.com/v1/places/{place}",
    headers={
        "X-Goog-Api-Key": key,
        "X-Goog-FieldMask": "rating,userRatingCount,googleMapsUri,reviews",
    },
)
with urllib.request.urlopen(req, timeout=30) as resp:
    data = json.load(resp)

try:
    with open(OUT) as f:
        old = json.load(f)
except (OSError, ValueError):
    old = {}

by_id = {r["id"]: r for r in old.get("reviews", []) if r.get("id")}
for r in data.get("reviews", []):
    if r.get("rating") != 5:
        continue
    text = (r.get("originalText") or r.get("text") or {}).get("text", "").strip()
    if not text:
        continue  # star-only reviews have nothing to quote
    author = r.get("authorAttribution") or {}
    rid = r.get("name") or (author.get("displayName", "") + r.get("publishTime", ""))
    by_id[rid] = {
        "id": rid,
        "name": author.get("displayName", "Google user"),
        "author_url": author.get("uri", ""),
        "text": text,
        "rating": 5,
        "published": r.get("publishTime", ""),
        "review_url": r.get("googleMapsUri", ""),
    }

reviews = sorted(by_id.values(), key=lambda r: r.get("published", ""), reverse=True)[:KEEP]
out = {
    "rating": data.get("rating", old.get("rating", 0)),
    "count": data.get("userRatingCount", old.get("count", 0)),
    "maps_url": data.get("googleMapsUri", old.get("maps_url", "")),
    "updated": datetime.now(timezone.utc).strftime("%Y-%m-%d"),
    "reviews": reviews,
}

# Only rewrite the file when something besides the date changed.
same = {k: v for k, v in out.items() if k != "updated"} == {k: v for k, v in old.items() if k != "updated"}
if same:
    print("No new reviews.")
    sys.exit(0)
with open(OUT, "w") as f:
    json.dump(out, f, indent=2, ensure_ascii=False)
    f.write("\n")
print(f"Saved {len(reviews)} five-star reviews (rating {out['rating']}, {out['count']} total).")
