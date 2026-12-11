"""Convert the installed SerendibSense Premium V2 sidebar to a site header."""
from pathlib import Path
import tempfile
import shutil

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / 'frontend' / 'src'
APP = SRC / 'App.tsx'
MAIN = SRC / 'main.tsx'
CSS = SRC / 'top-navigation.css'

STYLE = '''/* SerendibSense — horizontal website navigation. */
.app-shell { display: block; min-height: 100dvh; }
.site-header { position: sticky; top: 0; z-index: 40; background: #fffefa; border-bottom: 1px solid #dce4dc; box-shadow: 0 3px 16px #153e4009; }
.site-header-inner { max-width: 1500px; margin: 0 auto; min-height: 82px; padding: 10px 32px; display: flex; align-items: center; justify-content: space-between; gap: 24px; }
.site-header .brand { display: flex; flex: 0 0 auto; align-items: center; justify-content: space-between; gap: 16px; margin: 0; }
.site-header .brand-home { flex: none; width: auto; gap: 10px; }
.site-header .brand-home img { width: 49px; height: 59px; }
.site-header .brand-wordmark { font-size: 22px; }
.site-header .brand-wordmark small { font-size: 8px; letter-spacing: .65px; }
.site-header nav { display: flex; align-items: stretch; justify-content: flex-end; gap: 3px; min-width: 0; }
.site-header .nav-item { width: auto; display: inline-flex; flex: 0 0 auto; align-items: center; gap: 7px; white-space: nowrap; padding: 11px 10px; min-height: 45px; font-size: 13px; border-radius: 6px; }
.site-header .nav-item > svg:first-child { width: 16px; height: 16px; }
.site-header .nav-arrow { display: none; }
.site-header .nav-item.active { background: #e8f1eb; color: #075b60; }
.site-header .nav-item.active::before { top: auto; left: 11px; right: 11px; bottom: 2px; width: auto; height: 2px; border-radius: 2px; background: #e79b20; }
.site-header .mobile-nav-toggle { display: none; }
.main-shell { width: 100%; min-width: 0; }
.topbar { position: static; max-width: 1500px; margin: auto; background: transparent; box-shadow: none; border-bottom: 0; min-height: 49px; padding: 12px 32px 5px; }
.main-content { padding: 12px 32px 18px; max-width: 1500px; }
.travel-hero { grid-template-columns: minmax(0, 1fr) minmax(0, 1.1fr); min-height: 380px; }
.hero-copy { padding: clamp(28px, 4vw, 62px); }
.premium-slideshow { min-height: 380px; }
.gallery-grid { grid-template-columns: repeat(4,minmax(0,1fr)); }
html { scroll-padding-top: 96px; }
@media (max-width: 1120px) {
  .site-header-inner { display: block; min-height: 68px; padding: 9px 22px; }
  .site-header .brand-home img { width: 40px; height: 48px; }
  .site-header .brand-wordmark { font-size: 20px; }
  .site-header .mobile-nav-toggle { display: inline-flex; align-items: center; justify-content: center; border: 1px solid #c9d9d0; border-radius: 7px; background: #fff; color: #075b60; padding: 9px 13px; min-height: 42px; font-weight: 650; }
  .site-header nav { display: none; }
  .site-header.nav-open nav { display: grid; grid-template-columns: repeat(3,minmax(0,1fr)); gap: 5px; padding: 12px 0 3px; max-height: 60dvh; overflow-y: auto; }
  .site-header .nav-item { width: 100%; white-space: normal; }
  .gallery-grid { grid-template-columns: repeat(2,minmax(0,1fr)); }
  .topbar { padding-inline: 22px; }
  .main-content { padding-inline: 22px; }
}
@media (max-width: 800px) {
  .travel-hero { grid-template-columns: 1fr; min-height: 0; }
  .premium-slideshow { min-height: 320px; }
  .hero-copy { padding: 32px; }
}
@media (max-width: 600px) {
  .site-header-inner { padding: 8px 14px; }
  .site-header.nav-open nav { grid-template-columns: repeat(2,minmax(0,1fr)); }
  .site-header .nav-item { font-size: 12px; padding: 10px 8px; }
  .topbar { padding: 10px 14px 4px; }
  .main-content { padding: 10px 14px 12px; }
  .hero-copy { padding: 25px; }
  .premium-slideshow { min-height: 270px; }
}
@media (max-width: 380px) { .site-header .brand-wordmark { font-size: 18px; } .site-header .brand-home { gap: 6px; } .site-header .brand-home img { width: 34px; } .gallery-grid { grid-template-columns: 1fr; } }
'''

def replace_once(text, old, new):
    if text.count(old) != 1:
        raise SystemExit(f'Expected one match for {old[:80]!r}. No frontend files modified. Verify Premium V2 is installed.')
    return text.replace(old, new, 1)

def main():
    app = APP.read_text(encoding='utf-8-sig')
    entry = MAIN.read_text(encoding='utf-8-sig')
    if 'className={`site-header ' in app and "import './top-navigation.css'" in entry:
        print('Top navigation is already installed.'); return
    if 'TravelSlideshow' not in app or "import './premium.css'" not in entry:
        raise SystemExit('Premium V2 required. No frontend files modified.')
    opening = '<aside className={`sidebar ${menuOpen ? \'nav-open\' : \'\'}`}>'
    app = replace_once(app, opening, '<header className={`site-header ${menuOpen ? \'nav-open\' : \'\'}`}>\n        <div className="site-header-inner">')
    app = replace_once(app, '<div className="nav-label">Explore workspace</div>', '')
    start = app.index('        <div className="sidebar-bottom">')
    end = app.index('      </aside>', start) + len('      </aside>')
    app = app[:start] + '        </div>\n      </header>' + app[end:]
    # Short, recognizable website navigation labels; page titles remain unchanged.
    for before, after in [('AI Analyzer','AI Analyzer'), ('Batch Analysis','Batch Analysis'), ('Research Lab','Research'), ('Model Management','Models')]:
        if before != after:
            app = replace_once(app, f"label: '{before}'", f"label: '{after}'")
    entry = replace_once(entry, "import './premium.css'", "import './premium.css'\nimport './top-navigation.css'")
    backup = Path(tempfile.mkdtemp(prefix='serendib-topnav-backup-'))
    for p in (APP,MAIN,CSS):
        if p.exists(): shutil.copy2(p, backup/p.name)
    for p, value in ((APP,app),(MAIN,entry),(CSS,STYLE)):
        p.write_text(value,encoding='utf-8')
        print('Updated:',p.relative_to(ROOT))
    print('Backup:',backup)
    print('Top navigation installed. Run frontend lint and build.')

if __name__ == '__main__':
    main()
