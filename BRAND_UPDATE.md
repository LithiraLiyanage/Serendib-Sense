# SerendibSense brand refresh

Extract this archive into the existing Serendib-Sense repository root. The update adds a separate CSS design system, original logo assets, a source patcher, photo downloader and attribution document. It does not replace the existing frontend source files during extraction. Apply the patch with `python scripts/apply_brand_refresh.py` from the project root; the patcher checks expected source anchors before writing any source files. It updates App.tsx, AdvancedPages.tsx, PerformanceChart.tsx, main.tsx, index.html, and cloud_app.py (if present) to serve the brand assets.

Run `python scripts/download_brand_photos.py` to save the credited travel photographs locally. The photo bytes are not included in this ZIP because the environment could not download them. The browser has remote-image and color fallbacks. The script and UI need no new npm or Python packages.

Run `cd frontend`, `npm.cmd run lint`, `npm.cmd run build` on Windows. Then start the frontend and backend as usual and test the six pages. Keep any uncommitted changes backed up before applying; if an expected anchor is missing, the script stops without modifying source files. This package is based on the existing repository source inspected in GitHub. The patch and frontend build have not been run against your live local repository.
