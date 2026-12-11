from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / 'frontend/src'

def replace_once(s, old, new):
    if s.count(old) != 1:
        raise SystemExit(f'Expected one match for {old[:70]!r}; no source files modified.')
    return s.replace(old, new, 1)

app_path = SRC / 'App.tsx'
chart_path = SRC / 'PerformanceChart.tsx'
main_path = SRC / 'main.tsx'
index_path = ROOT / 'frontend/index.html'
advanced_path = SRC / 'AdvancedPages.tsx'
app, chart, main, index, advanced = [p.read_text(encoding='utf-8-sig') for p in (app_path, chart_path, main_path, index_path, advanced_path)]
if 'className="travel-hero"' in app:
    print('Brand refresh already applied.'); raise SystemExit(0)
app = replace_once(app, '''          <div className="brand-icon">
            <BrainCircuit size={30} />
          </div>
          <div>
            <strong>Serendib<span>Sense</span></strong>
            <small>TOURISM INTELLIGENCE</small>
          </div>''', '''          <button className="brand-home" onClick={() => setPage('dashboard')} aria-label="Serendib Sense home">
            <img src="/brand/logo.webp" alt="SerendibSense — Sri Lankan Tourism Intelligence" />
          </button>''')
app = replace_once(app, '              onClick={() => setPage(id)}', '              aria-current={page === id ? "page" : undefined}\n              onClick={() => setPage(id)}')
app = replace_once(app, '<div className="nav-label">WORKSPACE</div>', '<div className="nav-label">Explore workspace</div>')
app = replace_once(app, '''            <strong>DistilBERT Engine</strong>
            <p>Fine-tuned neural language model</p>
            <span className="engine-tag">NLP Research v1.0</span>''', '''            <strong>Research workspace</strong>
            <p>Three sentiment models, evaluated on Sri Lankan travel reviews.</p>
            <span className="engine-tag">Research edition · v1.0</span>''')
app = replace_once(app, "{health ? 'API Connected' : 'API Unavailable'}", "{health ? 'Service connected' : 'Service unavailable'}")
start = app.index('              <section className="hero">')
end = app.index('              </section>', start)+len('              </section>')
app = app[:start] + '''              <section className="travel-hero">
                <div className="hero-copy">
                  <span className="eyebrow">Sri Lanka / Tourism intelligence</span>
                  <h1>Listen to the<br />traveller's story<span>.</span></h1>
                  <p>Discover what visitors love, where experiences fall short, and what their feedback reveals about Sri Lankan tourism.</p>
                  <div className="hero-actions">
                    <button className="primary-button" onClick={() => setPage('analyzer')}>Analyze a review <ArrowRight size={17} /></button>
                    <button className="secondary-button" onClick={() => setPage('research')}>Explore research</button>
                  </div>
                  <div className="hero-foot"><span /> Built on real reviews · English-language analysis</div>
                </div>
                <figure className="destination-hero">
                  <img src="/brand/sigiriya.jpg" data-remote="true" alt="Sigiriya rock fortress rising above a forest in Sri Lanka" onError={(event) => {
                    const img = event.currentTarget
                    if (img.dataset.remote === 'true') { img.dataset.remote = 'false'; img.src = 'https://thumb.wikimedia.org/wikipedia/commons/thumb/8/8e/Sigiriya_Rock_Fortress_View_from_Pidurangala_Rock.jpg/1280px-Sigiriya_Rock_Fortress_View_from_Pidurangala_Rock.jpg' }
                    else img.style.visibility = 'hidden'
                  }} />
                  <figcaption><div><small>THE ISLAND IN FOCUS</small><strong>Sigiriya, Sri Lanka</strong></div><a href="https://commons.wikimedia.org/wiki/File:Sigiriya_Rock_Fortress_View_from_Pidurangala_Rock.jpg" target="_blank" rel="noreferrer">Photo: Gayomiw · CC BY-SA 4.0</a></figcaption>
                </figure>
              </section>''' + app[end:]
app = replace_once(app, '<h2>Research overview</h2>', '<h2>Research at a glance</h2>')
app = replace_once(app, '<p>Measured test-set performance</p>', '<p>Measured results from the held-out evaluation dataset.</p>')
app = replace_once(app, '              <section className="panel chart-panel">', '              <div className="dashboard-details">\n              <section className="panel chart-panel">')
app = replace_once(app, '''                  Evaluation labels are derived from review ratings.
                </p>
              </section>''', '''                  Evaluation labels are derived from review ratings.
                </p>
              </section>
              <aside className="context-card">
                <figure className="context-photo">
                  <img src="/brand/ella.jpg" data-remote="true" loading="lazy" alt="A train crossing Nine Arch Bridge in Ella" onError={(event) => {
                    const img = event.currentTarget
                    if (img.dataset.remote === 'true') { img.dataset.remote = 'false'; img.src = 'https://thumb.wikimedia.org/wikipedia/commons/thumb/d/db/Nine_Arch_Bridge_in_Ella.jpg/1280px-Nine_Arch_Bridge_in_Ella.jpg' }
                    else img.style.visibility = 'hidden'
                  }} />
                  <figcaption><a href="https://commons.wikimedia.org/wiki/File:Nine_Arch_Bridge_in_Ella.jpg" target="_blank" rel="noreferrer">Photo: Dilshan255 · CC BY-SA 4.0</a></figcaption>
                </figure>
                <div className="context-copy">
                  <span className="eyebrow">From insight to action</span>
                  <h2>Make feedback useful.</h2>
                  <p>Compare many reviews at once or explore the words that influenced a prediction.</p>
                  <button onClick={() => setPage('batch')} className="tool-link"><Layers size={18} /> Batch analysis <ArrowRight size={16} /></button>
                  <button onClick={() => setPage('explain')} className="tool-link"><BrainCircuit size={18} /> Explain a prediction <ArrowRight size={16} /></button>
                </div>
              </aside>
              </div>''')
app = replace_once(app, '<main className="main-content">', '<main className="main-content" id="main-content">')
app = replace_once(app, '        </main>', '''          <footer className="workspace-footer"><span>SerendibSense · Sri Lankan Tourism Intelligence</span><a href="https://creativecommons.org/licenses/by-sa/4.0/" target="_blank" rel="noreferrer">Photography license: CC BY-SA 4.0</a></footer>
        </main>''')
app = replace_once(app, '<Sparkles size={15} /> NATURAL LANGUAGE PROCESSING', 'Review intelligence')
app = replace_once(app, '<h1>AI Sentiment Analyzer</h1>', '<h1>Understand a review.</h1>')
app = replace_once(app, '<BrainCircuit size={58} strokeWidth={1} />', '<MessageSquare size={42} strokeWidth={1.4} />')
# Page transitions use a keyed content wrapper, without remounting App state.
app = replace_once(app, '          {page === \'dashboard\' && (', '          <div className="page-enter" key={page}>\n          {page === \'dashboard\' && (')
app = replace_once(app, '          <footer className="workspace-footer">', '          </div>\n          <footer className="workspace-footer">')
# Remove obsolete chart colors; keep data and component implementation untouched.
for old,new in {'#233638':'#e3e8e4','#9bb1b2':'#526a68','#203637':'#edf4f1','#132528':'#ffffff','#345457':'#dce6e2','#2dd4bf':'#087b7d','#818cf8':'#d89020'}.items():
    chart = chart.replace(old,new)
chart = replace_once(chart, '              borderRadius: 10,', '              borderRadius: 8,\n              color: "#143c3d",')
main = replace_once(main, "import './index.css'", "import './index.css'\nimport './brand.css'")
index = replace_once(index, '<title>frontend</title>', '<title>SerendibSense | Sri Lankan Tourism Intelligence</title>\n    <meta name="theme-color" content="#075b60" />\n    <meta name="description" content="Explore Sri Lankan tourism feedback with sentiment analysis and transparent machine learning research." />')
index = replace_once(index, 'href="/favicon.svg"', 'href="/brand/mark.png"')
index = replace_once(index, 'type="image/svg+xml"', 'type="image/png"')
# Keep advanced-page logic and API calls; simplify visual headings only.
for old,new in [('BULK INTELLIGENCE','Review collections'),('INTERPRETABLE MACHINE LEARNING','Prediction transparency'),('RESEARCH & EXPERIMENTS','Evaluation & methodology'),('MODEL REGISTRY','Available models')]:
    advanced = replace_once(advanced, old, new)
# The unified cloud app serves only explicitly mounted static directories.
cloud_path = ROOT / 'backend/cloud_app.py'
updates = [(app_path,app),(chart_path,chart),(main_path,main),(index_path,index),(advanced_path,advanced)]
if cloud_path.exists():
    cloud = cloud_path.read_text(encoding='utf-8-sig')
    if '"/brand"' not in cloud:
        cloud = replace_once(cloud, '        Mount("/", app=api_app),', '        Mount("/brand", app=StaticFiles(directory=DIST_DIR / "brand")),\n        Mount("/", app=api_app),')
        updates.append((cloud_path,cloud))
for p,s in updates:
    p.write_text(s,encoding='utf-8')
    print('Updated:',p.relative_to(ROOT))
print('Brand refresh applied. Run frontend lint and build.')
