# SerendibSense Premium V2

Requires the existing Brand Refresh V1 installed in the React frontend. This is an incremental update, not a replacement for the backend or trained models.

1. Stop the running Vite server, check `git status --short`, and keep a backup of any local work.
2. Extract the ZIP into the repository root (not a separate nested directory).
3. Run `python scripts/apply_premium_v2.py`. It validates expected V1 source anchors before writing and saves a backup outside the repository. Do not run the V1 apply script again.
4. Run `python scripts/download_premium_photos.py`. Existing local JPEGs are retained; unavailable photos use fallback URLs or an explicit placeholder. Network errors can be retried.
5. In `frontend`, run `npm.cmd run lint`, `npm.cmd run build`, then `npm.cmd run dev` only after the checks pass.
6. Start the backend separately as before. Test all six pages, desktop/mobile widths, slideshow controls, API errors, prediction, batch CSV, XAI, and model selection.

Changes: compact original-logo navigation, mobile menu, sticky desktop header, eight-photo slideshow with manual controls and reduced-motion support, animated real API metrics, expandable destination gallery, refined chart motion, tables/forms/cards, project footer, visible photo attribution.

Photos are illustrative, not destination-level statistics. Source and license details: `docs/premium_photo_credits.md`. The update includes a manifest/downloader, not the photo JPEG binaries. No new npm dependencies, model files, tokens, or deployment changes. The existing V1 cloud static `/brand` mount remains unchanged.
