# Dentocare Dental Clinic — Bhilai

Website for Dentocare Dental Clinic (Dr. Shashank Katiyar & Dr. Lovepreet Katiyar), Junwani, Bhilai, Chhattisgarh.

## Structure

- `dist/` — the ready website (HTML, CSS, JS, images). This is what should be deployed/hosted.
- `build.py`, `data.py`, `generate.py` — Python static-site generator that produces everything in `dist/`.

## Regenerating the site

```
python3 generate.py
```

This reads content from `data.py` and templates from `build.py`, and writes all HTML pages into `dist/`. It does not touch `dist/css`, `dist/js` or `dist/images`.
