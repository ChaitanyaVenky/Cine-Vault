<p align="center">
  <img src="packaging/icon-preview.png" alt="CineVault icon" width="128" height="128">
</p>

<h1 align="center">CineVault</h1>

<p align="center">
  A fast, local movie &amp; series picker that scans your folders and builds a mood-based wall with <strong>IMDb / TMDb ratings</strong>, <strong>genres</strong>, and <strong>synopses</strong>—so choosing tonight's movie takes seconds.
</p>

<p align="center">
  <a href="https://github.com/ChaitanyaVenky/Cine-Vault/releases/latest"><strong>Download CineVault-Setup.exe (Windows)</strong></a>
  &nbsp;·&nbsp;
  <a href="#features">Features</a>
  &nbsp;·&nbsp;
  <a href="#api-keys">API Keys</a>
  &nbsp;·&nbsp;
  <a href="#run-from-source">Run from Source</a>
</p>

---

## Install (Windows)

1. Download **`CineVault-Setup.exe`** from the [latest release](https://github.com/ChaitanyaVenky/Cine-Vault/releases/latest) (or build it yourself with `packaging\build.ps1`).
2. Run the installer and launch **CineVault** from the Start menu or Desktop.
3. CineVault opens in its own **native Windows desktop window** (`pywebview` / WebView2) with its own taskbar icon.
4. On first launch, enter a free API key (**TMDb** for unlimited ratings, or **OMDb** for official IMDb ratings—or both). Your data, database, and keys stay strictly local in `%APPDATA%\CineVault`.

## Features

- **Unlimited ratings via TMDb fallback** — Use a free **TMDb** key for effectively unlimited scanning and ratings (`vote_average` / `vote_count`), or combine **OMDb + TMDb** so CineVault prefers official IMDb ratings and seamlessly falls back to TMDb when OMDb's 1,000/day free limit is reached.
- **Live daily API quota & queue progress** — Shows today's remaining OMDb quota, TMDb unlimited status, and queued titles right in the top bar on page load, inside **Library & Settings**, and live during scans (`Rated`, `Unmatched`, `Errors`, `Queue left`, `OMDb left`, `TMDb ∞`).
- **Mood grouping by default** — Automatically classifies titles from their genres *and* synopsis into moods (*Mind-bending*, *Edge of your seat*, *Action-packed*, *Epic & adventurous*, *Feel-good & fun*, *Heartfelt*, *Dark & gritty*). Switch between **Mood**, **Genre**, **Rating**, or **None**.
- **Tonight's pick & Surprise me** — Smart hero banner picks an unwatched, top-rated match from your current filters.
- **Compact cards & instant hover synopsis** — Hover any card to read the synopsis; click for full details (cast, director, rating source `IMDb` / `TMDb`, quality, file path, and **Open folder** in Explorer).
- **Watched & Favourites** — Mark titles **watched** (dimmed and skipped by Tonight's pick, or hide with *Unwatched*) or **favourite** (heart icon + *Favourites* filter).
- **Smart local scanner** — Automatically skips samples, clips under 50 MB, and phone/WhatsApp videos; parses noisy release names (`YTS`, `RARBG`, `1080p`, `10bit`, etc.), groups TV episodes into series cards, and keeps metadata across rescans.
- **Cross-platform 3D clapperboard icon** — Bundled for Windows (`16–256px` `.ico`), web (`.svg` + `favicon.ico`), and Android/PWA (`manifest.webmanifest` + `180/192/512px` PNGs).
- **Keyboard shortcuts** — `/` focuses search, `Esc` closes dialogs, `Enter` opens the focused card.

## API Keys

Add keys during first-run setup or anytime in **Library → API keys** (or via `.env`):

| Provider | Limit | What it provides | Sign up |
| :--- | :--- | :--- | :--- |
| **TMDb** *(recommended)* | Free, effectively unlimited | Ratings (`vote_average` / `vote_count`), genres, synopses, high-res posters, fuzzy title matching | [themoviedb.org/settings/api](https://www.themoviedb.org/settings/api) |
| **OMDb** *(optional / IMDb)* | Free, 1,000 requests/day | Official IMDb ratings, vote counts, cast, director, runtime, synopses | [omdbapi.com/apikey.aspx](https://www.omdbapi.com/apikey.aspx) |

## Run from Source

```bat
pip install -r requirements.txt
python desktop.py       # Native Windows desktop window
python server.py        # Browser tab at http://127.0.0.1:8508
```

## Build Windows Installer

```powershell
powershell -ExecutionPolicy Bypass -File packaging\build.ps1
```

Outputs `dist\CineVault\CineVault.exe` (portable) and `dist\CineVault-Setup.exe` (Inno Setup installer).

## Tests

```bat
python -m pytest tests -q
```

## Project Layout

- `desktop.py` — Native desktop launcher (`uvicorn` + `pywebview` WebView2 window)
- `server.py` — Starlette API + static host, background scan worker, quota & progress endpoints
- `metadata.py` — Concurrent OMDb/TMDb lookup, automatic TMDb fallback, series metadata propagation
- `database.py` — SQLite (`WAL` mode) storage, automatic migrations, daily OMDb quota tracking
- `scanner.py` — Video discovery, filename parsing (`guessit` + regex), TV series grouping
- `moods.py` / `library.py` — Mood classification, UI item builder, library stats
- `actions.py` — Native Windows `IFileOpenDialog` folder picker and Explorer reveal helper
- `web/` — `index.html`, `style.css`, `app.js`, `manifest.webmanifest`, icons (no build step)
- `packaging/` — `icon-source.png`, `make_icon.py`, `cinevault.ico`, `build.ps1`, `installer.iss`
- `tests/` — Unit and API tests (`pytest`)
