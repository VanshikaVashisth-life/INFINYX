# INFINYX — Track · Cover · Niche

> **Personal learning platform** — DSA, CS Core, skills, projects, internships, hackathons, GSoC, PPO, content. Sab kuch ek jagah.

![status](https://img.shields.io/badge/status-LIVE-FFC531) ![pages](https://img.shields.io/badge/pages-16-black) ![stack](https://img.shields.io/badge/stack-vanilla%20JS-blue) ![build](https://img.shields.io/badge/build-zero-orange)

## ✨ Kya hai ismein

| Section | Kya karta hai |
|---|---|
| **HOME** | Smart daily dashboard — aaj ka problem, tasks, streaks, aur **saari deadlines** (internships + hackathons + projects) |
| **SHEET (LOOP.)** | Striver A2Z — 455 problems, 18 steps, E/M/H progress, filters, **search**, tap-to-solve |
| **CS Core** | OS / DBMS / CN / OOP — 53 checkable topics + interview questions |
| **SKILLS** | Web dev, AIML, design — kab, kaise, aur **PROOF** kya hoga |
| **PROJECTS** | 7-project pipeline (Dec 2026 → 2028) — har project ka A-to-Z build plan |
| **SEM OVERVIEW** | Har semester ka complete snapshot — targets + deadlines + opportunities (auto-collected) |
| **PLAN / REVIEW** | 82-week plan, month plan, auto week-review with score + feedback |
| **APPLY** | Researched opportunities — internships, women-only programs, off-campus drives + career calendar |
| **TRACKER** | Application tracker with status flow |
| **HACKATHONS (ORBIT.)** | Event calendar + winning formula |
| **OPEN SOURCE (BEYOND.)** | GSoC timeline + prep + plan B |
| **PPO & NETWORK** | PPO playbook (30-60-90) + cold DM templates + referral math |
| **CONTENT (INFINYX.)** | Brand system + post templates + auto-drafted daily post |
| **CHECKLISTS / SETTINGS** | Resume, GitHub, portfolio checklists + backup |

## 🚀 Run locally

```bash
# zero build step — any static server works:
npx serve .
# ya python:
python3 serve.py   # (optional dev server on :4173)
```

## ☁️ Deploy (Vercel)

1. Push this repo to GitHub
2. [vercel.com](https://vercel.com) → **Sign up with GitHub**
3. **Add New → Project** → import this repo → Framework: **Other** → **Deploy**
4. Live at `your-project.vercel.app` 🎉 — har `git push` pe auto-deploy

## 📱 Phone pe

Site khulne ke baad browser menu → **"Add to Home Screen"** — app icon ban jaayega.

## 📁 Structure

```
├── index.html            # shell + sidebar navigation
├── styles.css            # INFINYX theme (black + electric amber)
├── app.js                # platform logic (16 pages)
├── data.js               # plans, opportunities, templates (researched)
├── sheetdata.js          # A2Z sheet — 455 problems + links
├── sw.js + manifest      # PWA (offline support)
├── icons/                # app icons
└── INFINYX-App-offline.html  # single-file version (backup)
```

## 💾 Data

Sab data browser ke **localStorage** mein save hota hai — login nahi chahiye.
Backup/restore: **Settings → Backup download (JSON)**.

---

**INFINYX — Track · Cover · Niche.** Complete hona zaroori nahi, chalta rehna zaroori hai. ⚡
