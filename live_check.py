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


def fetch_json(url, data=None, timeout=20):
    headers = {"User-Agent": "Mozilla/5.0", "Accept": "application/json"}
    if data is not None:
        headers["Content-Type"] = "application/json"
        data = json.dumps(data).encode("utf-8")
    req = urllib.request.Request(url, data=data, headers=headers)
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return json.loads(r.read().decode("utf-8", "ignore"))


def check_contests():
    """Upcoming programming contests -> contests.json (app reads automatically)."""
    contests = []

    # Codeforces — public API
    try:
        cf = fetch_json("https://codeforces.com/api/contest.list?gym=false")
        for c in cf.get("result", []):
            if c.get("phase") != "BEFORE":
                continue
            contests.append({
                "name": c.get("name", "Codeforces Round"),
                "platform": "Codeforces",
                "start": int(c.get("startTimeSeconds", 0)),
                "dur": int(c.get("durationSeconds", 0)),
                "url": "https://codeforces.com/contest/" + str(c.get("id", "")),
            })
    except Exception as e:
        print("codeforces fail:", e)

    # LeetCode — contest page via reader proxy (API is Cloudflare-blocked).
    # Page shows: link, countdown ("7d 04:23:28" / "16:23:28"), name, date string.
    try:
        import re
        req = urllib.request.Request(
            "https://r.jina.ai/https://leetcode.com/contest/",
            headers={"User-Agent": "MAD-LiveCheck/1.0"},
        )
        with urllib.request.urlopen(req, timeout=40) as r:
            text = r.read().decode("utf-8", "ignore")
        seen = set()
        now_ts = int(datetime.datetime.utcnow().timestamp())
        for m in re.finditer(r"contest/((weekly|biweekly)-contest-(\d+))", text):
            slug, kind, num = m.group(1), m.group(2), m.group(3)
            if slug in seen:
                continue
            seen.add(slug)
            seg = text[m.end():m.end() + 400]
            cd = re.search(r"(?:(\d+)d\s+)?(\d{1,2}):(\d{2}):(\d{2})", seg)
            if not cd:  # past contest (no countdown) — skip
                continue
            secs = int(cd.group(1) or 0) * 86400 + int(cd.group(2)) * 3600 + int(cd.group(3)) * 60 + int(cd.group(4))
            name = kind.capitalize() + " Contest " + num
            contests.append({
                "name": name,
                "platform": "LeetCode",
                "start": now_ts + secs,
                "dur": 5400,
                "url": "https://leetcode.com/contest/" + slug + "/",
            })
        print(f"leetcode: {len([c for c in contests if c['platform'] == 'LeetCode'])} upcoming")
    except Exception as e:
        print("leetcode fail:", e)

    # CodeChef — future_contests with ISO dates
    try:
        cc = fetch_json("https://www.codechef.com/api/list/contests/all")
        for c in (cc.get("future_contests") or [])[:6]:
            start = 0
            iso = c.get("contest_start_date_iso") or ""
            try:
                start = int(datetime.datetime.fromisoformat(iso).timestamp())
            except Exception:
                pass
            if not start:
                continue
            contests.append({
                "name": c.get("contest_name", "CodeChef Contest"),
                "platform": "CodeChef",
                "start": start,
                "dur": 0,
                "url": "https://www.codechef.com/" + str(c.get("contest_code", "")),
            })
    except Exception as e:
        print("codechef fail:", e)

    now = int(datetime.datetime.utcnow().timestamp())
    contests = [c for c in contests if c["start"] > now - 3600]
    contests.sort(key=lambda c: c["start"])
    with open("contests.json", "w", encoding="utf-8") as f:
        json.dump({"generated": datetime.date.today().isoformat(), "contests": contests[:14]},
                  f, indent=2, ensure_ascii=False)
    print(f"contests.json written ({len(contests[:14])} upcoming)")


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
    check_contests()


if __name__ == "__main__":
    main()
