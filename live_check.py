#!/usr/bin/env python3
"""MAD — Live opportunity checker.

Runs daily in GitHub Actions. Checks whether application windows are actually
LIVE and writes livedata.json, which the app reads automatically.

Heuristic: fetch page text (via r.jina.ai reader so JS-rendered pages work),
then look for signals like "apply"/"register"/year mentions.
"""
import datetime
import json
import urllib.request

TARGETS = [
    {
        "id": "step27",
        "url": "https://buildyourfuture.withgoogle.com/programs/step/",
        "any": ["apply now", "applications are open", "accepting applications", "application deadline"],
        "note": "Google STEP page",
    },
    {
        "id": "imaginecup",
        "url": "https://imaginecup.microsoft.com/",
        "any": ["register", "sign up", "apply", "2027"],
        "note": "Microsoft Imagine Cup",
    },
    {
        "id": "hackwithinfy",
        "url": "https://www.hackwithinfy.com/",
        "any": ["register", "apply", "2027", "2028"],
        "note": "Infosys HackWithInfy",
    },
    {
        "id": "codevita",
        "url": "https://codevita.tcsapps.com/",
        "any": ["register", "login", "2027"],
        "note": "TCS CodeVita",
    },
    {
        "id": "jncasr",
        "url": "https://www.jncasr.ac.in/academic/fandeprogrammes/srfp/",
        "any": ["apply online", "last date", "application deadline", "2027"],
        "note": "JNCASR SRFP",
    },
    {
        "id": "gsolution",
        "url": "https://developers.google.com/community/solution-challenge",
        "any": ["2027", "register", "apply"],
        "note": "Google Solution Challenge",
    },
    {
        "id": "engage27",
        "url": "https://careers.microsoft.com/v2/global/en/students.html",
        "any": ["engage", "2nd year", "second year", "2027"],
        "note": "Microsoft students page",
    },
]


def fetch_text(url, timeout=25):
    req = urllib.request.Request(
        "https://r.jina.ai/" + url,
        headers={"User-Agent": "MAD-LiveCheck/1.0"},
    )
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return r.read().decode("utf-8", "ignore").lower()
    except Exception:
        try:
            req2 = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
            with urllib.request.urlopen(req2, timeout=timeout) as r:
                return r.read().decode("utf-8", "ignore").lower()
        except Exception as e:
            return None


def main():
    today = datetime.date.today().isoformat()
    out = {}
    for t in TARGETS:
        text = fetch_text(t["url"])
        if text is None:
            out[t["id"]] = {"live": False, "note": "page check fail — manually dekho", "checked": today}
            continue
        live = any(p.lower() in text for p in t["any"])
        out[t["id"]] = {
            "live": live,
            "note": ("signals mile — LIVE lagta hai!" if live else "koi apply signal nahi — abhi live nahi"),
            "checked": today,
        }
        print(f"{t['id']}: live={live} ({out[t['id']]['note']})")
    with open("livedata.json", "w", encoding="utf-8") as f:
        json.dump(out, f, indent=2, ensure_ascii=False)
    print("livedata.json written")


if __name__ == "__main__":
    main()
