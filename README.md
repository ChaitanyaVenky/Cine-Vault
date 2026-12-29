# CineVault — local movie picker

Scan your local movies folder and get a mood-based wall of everything you own, with **IMDb / TMDb ratings**, **genres** and **synopses**, so choosing tonight's movie takes seconds.

## Install (Windows)

Download **`CineVault-Setup.exe`** from the [latest release](https://github.com/ChaitanyaVenky/Movie-Rating-Local/releases/latest) (or build it yourself with `packaging\build.ps1`), run it, and launch **CineVault** from the Start menu or desktop. It opens in its own native desktop window (via `pywebview` / WebView2). On first launch it asks for a free API key (**TMDb** for unlimited ratings, or **OMDb** for official IMDb ratings) and links you to where to get one. Your data lives in `%APPDATA%\CineVault`.

## Run from source

```bat
pip install -r requirements.txt
python desktop.py       (native app window)
python server.py        (browser tab at http://127.0.0.1:8508)
```

## Features

- **Unlimited ratings via TMDb fallback**: use a free **TMDb** API key for unlimited scanning and ratings (`vote_average` / `vote_count`), or combine **OMDb + TMDb** so CineVault prefers official IMDb ratings and seamlessly falls back to TMDb when OMDb's 1,000/day free limit is reached.
- **Live daily API quota & queue progress**: the top bar pill shows today's remaining OMDb quota, TMDb unlimited status, and queued titles right on page load—plus live `Rated / Unmatched / Errors / Queue left / OMDb left` chips during scans.
- **Mood grouping by default**: movies are classified from their genres *and* synopsis into moods (Mind-bending, Edge of your seat, Action-packed, Epic & adventurous, Feel-good & fun, Heartfelt, Dark & gritty). Switch to Genre, rating tiers, or no grouping.
- **Compact cards**: hover for the synopsis, click for full details (cast, director, rating source, quality, open in Explorer).
- **Tonight's pick** banner + **Surprise me** shuffle (respects filters, prefers unwatched, top-rated).
- Mood chips, genre filter, minimum-rating slider, sort, instant search across title, synopsis, cast and mood.
- Mark titles **watched** (dimmed, skipped by Tonight's pick, hide them with *Unwatched*) or **favourite** (heart, filter with *Favourites*). Stored locally.
- **Cross-platform vault-play icon**: crisp coral-and-obsidian icon bundled for Windows (`16–256px` `.ico`), web (`.svg` + `favicon.ico`), and Android/PWA (`manifest.webmanifest` + `180/192/512px` PNGs).
- Keyboard shortcuts (`/` search, `Esc` close).

## API keys

Entered in the first-run dialog (or **Library → API keys**, or `.env`):

- **TMDb** (free, effectively unlimited): https://www.themoviedb.org/settings/api — recommended for large libraries; provides ratings, genres, synopses, and high-res posters.
- **OMDb** (free, 1,000 requests/day): https://www.omdbapi.com/apikey.aspx — official IMDb ratings, cast, director, and synopses.

## Layout

- `desktop.py` — desktop launcher (`uvicorn` + `pywebview` native window); `packaging/` — icon generator, PyInstaller + Inno Setup build
- `server.py` — Starlette API + static hosting, background scan worker, quota endpoints
- `web/` — `index.html`, `style.css`, `app.js`, `manifest.webmanifest`, icons (no build step)
- `moods.py` — mood classification; `library.py` — rows → UI items and stats
- `scanner.py`, `metadata.py`, `database.py`, `actions.py` — discovery, OMDb/TMDb + daily quota tracking, SQLite, Windows helpers
- `tests/` — `python -m pytest tests -q`
