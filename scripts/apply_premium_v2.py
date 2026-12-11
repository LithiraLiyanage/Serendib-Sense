"""Apply Premium V2 on top of the installed SerendibSense Brand Refresh (V1)."""
from pathlib import Path
import re
import shutil
import tempfile

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / 'frontend/src'

def once(text, old, new):
    if text.count(old) != 1:
        raise SystemExit(f'Expected one match for {old[:95]!r}. No application source files changed. Check that Brand Refresh V1 is installed.')
    return text.replace(old, new, 1)

app_path, main_path, chart_path = (SRC / name for name in ('App.tsx','main.tsx','PerformanceChart.tsx'))
app, main, chart = [p.read_text(encoding='utf-8-sig') for p in (app_path, main_path, chart_path)]
if 'import { AnimatedNumber, DestinationGallery, TravelSlideshow, WorkspaceFooter }' in app:
    print('Premium V2 already installed.'); raise SystemExit(0)
if 'className="travel-hero"' not in app or "import './brand.css'" not in main:
    raise SystemExit('Brand Refresh V1 is required. No application source files changed.')
app = once(app, "import type { AdvancedPage } from './AdvancedPages'", "import type { AdvancedPage } from './AdvancedPages'\nimport { AnimatedNumber, DestinationGallery, TravelSlideshow, WorkspaceFooter } from './PremiumTravel'")
app = once(app, "  const [health, setHealth]", "  const [menuOpen, setMenuOpen] = useState(false)\n\n  const [health, setHealth]")
app = once(app, '<aside className="sidebar">', '<aside className={`sidebar ${menuOpen ? \'nav-open\' : \'\'}`}>')
app = once(app, '''          <button className="brand-home" onClick={() => setPage('dashboard')} aria-label="Serendib Sense home">
            <img src="/brand/logo.webp" alt="SerendibSense — Sri Lankan Tourism Intelligence" />
          </button>''', '''          <button className="brand-home" onClick={() => { setPage('dashboard'); setMenuOpen(false); window.scrollTo(0, 0) }} aria-label="Serendib Sense home">
            <img src="/brand/mark.png" alt="" />
            <span className="brand-wordmark">Serendib<em>Sense</em><small>TOURISM INTELLIGENCE</small></span>
          </button>
          <button type="button" className="mobile-nav-toggle" aria-expanded={menuOpen} aria-controls="workspace-navigation" onClick={() => setMenuOpen(open => !open)}>{menuOpen ? 'Close ×' : 'Menu ☰'}</button>''')
app = once(app, '<nav>', '<nav id="workspace-navigation" aria-label="Workspace navigation">')
app = once(app, 'onClick={() => setPage(id)}', 'onClick={() => { setPage(id); setMenuOpen(false); window.scrollTo(0, 0) }}')
start = app.index('                <figure className="destination-hero">')
end = app.index('</figure>',start)+len('</figure>')
app = app[:start] + '                <TravelSlideshow />' + app[end:]
for old,new in [
    ("{report?.test_records.toLocaleString() ?? '—'}",'<AnimatedNumber value={report?.test_records} />'),
    ("{transformer ? percentage(transformer.accuracy) : '—'}",'<AnimatedNumber value={transformer ? transformer.accuracy * 100 : undefined} percent />'),
    ("{transformer ? percentage(transformer.macro_f1) : '—'}",'<AnimatedNumber value={transformer ? transformer.macro_f1 * 100 : undefined} percent />'),
    ("{report ? Object.keys(report.models).length : '—'}",'<AnimatedNumber value={report ? Object.keys(report.models).length : undefined} />')]:
    app = once(app,old,new)
app = once(app, '''              </aside>
              </div>''', '''              </aside>
              </div>
              <DestinationGallery />''')
app = once(app, '''<footer className="workspace-footer"><span>SerendibSense · Sri Lankan Tourism Intelligence</span><a href="https://creativecommons.org/licenses/by-sa/4.0/" target="_blank" rel="noreferrer">Photography license: CC BY-SA 4.0</a></footer>''', '<WorkspaceFooter />')
# Focus on the start of each page after navigation, including CTA buttons.
app = once(app, '  async function analyzeReview() {', '''  useEffect(() => {
    window.scrollTo(0, 0)
  }, [page])

  async function analyzeReview() {''')
main = once(main,"import './brand.css'", "import './brand.css'\nimport './premium.css'")
# Keep the actual chart data intact; disable chart motion for reduced-motion users.
chart = once(chart,'          <Bar\n            dataKey="Accuracy"','          <Bar\n            isAnimationActive={!window.matchMedia(\'(prefers-reduced-motion: reduce)\').matches}\n            animationDuration={950}\n            dataKey="Accuracy"')
chart = once(chart,'          <Bar\n            dataKey="Macro F1"','          <Bar\n            isAnimationActive={!window.matchMedia(\'(prefers-reduced-motion: reduce)\').matches}\n            animationDuration={1100}\n            dataKey="Macro F1"')
# All checks pass before any write. Back up every edited file outside the repo.
updates = [(app_path,app),(main_path,main),(chart_path,chart)]
backup = Path(tempfile.mkdtemp(prefix='serendib-premium-v2-backup-'))
for path,_ in updates:
    shutil.copy2(path,backup/path.name)
for path,content in updates:
    path.write_text(content,encoding='utf-8')
    print('Updated:',path.relative_to(ROOT))
print('Backup:',backup)
print('Premium V2 applied. Run frontend lint and build.')
