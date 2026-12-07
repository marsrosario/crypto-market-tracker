# Crypto Market Tracker

A Python-generated crypto dashboard with fictional prices, asset filtering, a demo price series, CSV export and optional authenticated API snapshot.

## Run locally

Requires Python 3.9+; no third-party dependencies. Open `index.html` directly in your browser, or regenerate it:

```bash
python app.py
python -m unittest -v
```

## Publish

Upload the repository contents, then in GitHub Pages settings choose the main branch and root folder to serve `index.html`. No backend or API key is needed for the demo.

## Project provenance

This educational project is based on a Mimo Python practice exercise. The dashboard, expanded logic, tests and documentation were developed with AI assistance. All practice data is fictional. No company data or credentials are included. Verify that the applicable Mimo course terms permit sharing before publishing.

## Optional API snapshot

The demo prices and seven-observation histories are invented, not current or historical market quotes. To try the original Mimo API, set `MIMO_CRYPTO_CRAZE_API_KEY` locally using your own authorized access and run `python app.py --live`. This writes `live_snapshot.html` (ignored by Git), without including your key in HTML. External API availability and authentication have not been verified; the offline demo is independent. The live mode does not invent historical prices. Never commit credentials.
