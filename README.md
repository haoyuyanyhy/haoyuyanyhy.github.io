# Personal website

Plain HTML and CSS, with no build step. GitHub Pages serves these files as they are.

## Files

| File | What it is |
|---|---|
| `index.html` | Home: intro, bio, Now note, research, manuscripts, Misc |
| `playground.html` | Side projects: the game, music, videos |
| `assets/css/style.css` | All styling. Colors are the tokens at the top (light and dark) |
| `assets/js/theme.js` | Light/dark toggle |
| `assets/img/` | Portrait, favicon |
| `assets/HaoyuYan_CV.pdf` | Web CV, generated (see below). Never copy the application PDF here |
| `tools/` | `make_web_cv.py` (CV without phone), `make_portrait.py` (crop photo, strip EXIF) |

## Updating the CV

**Rule: the public CV never contains the phone number.** After editing the application CV, run:

```powershell
python tools/make_web_cv.py
```

It edits a temporary copy (your original .docx is untouched), exports the PDF through Word, and deletes the result if any phone number survives.

## Preview locally

```powershell
python -m http.server 8123
```

Then open http://localhost:8123.

## Publish on GitHub Pages

1. On GitHub, create a **public** repo named exactly `<username>.github.io`.
2. Push this folder to it:

   ```powershell
   git init
   git add .
   git commit -m "First version of personal site"
   git branch -M main
   git remote add origin https://github.com/<username>/<username>.github.io.git
   git push -u origin main
   ```

3. Wait about a minute, then the site is at `https://<username>.github.io`.
   If it doesn't appear, go to the repo's Settings → Pages and set Source to "Deploy from a branch", branch `main`, folder `/ (root)`.

To update the site later, edit the files, commit, and push.

## Updating the game

The game (`D:\Game_Creation\Game_ProjectFile\gta-5`) has a "Web" export preset that writes straight into `play/`.
It uses the single-threaded templates in `D:\Game_Creation\export_templates\4.5.1.stable\`, because GitHub Pages can't send the headers a threaded build needs.
To re-export after changing the game:

```powershell
cd D:\Game_Creation
.\Godot_v4.5.1-stable_win64_console.exe --headless --path Game_ProjectFile\gta-5 --export-release "Web" D:\Academic\personal-website\play\index.html
```

## Media

- Music: `assets/media/*.m4a`, compressed from the WAV renders (AAC 192 kbps, 1 dB headroom).
- Videos: hosted on YouTube and embedded with `youtube-nocookie.com`. They're too large for GitHub (100 MB per-file limit).

## Search (Google Search Console)

The site is verified in Google Search Console via `google0b9358a105c447fb.html`.
**Don't delete or rename that file**, or the verification is lost.
`sitemap.xml` lists the pages; add any new page to it and update `lastmod`.
