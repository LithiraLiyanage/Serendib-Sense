import { lazy, Suspense, useEffect, useState } from 'react'
import {
  Activity,
  ArrowRight,
  BrainCircuit,
  Database,
  FlaskConical,
  LayoutDashboard,
  MessageSquare,
  Sparkles,
  ChevronRight,
  Layers,
  Cpu,
  BarChart3,
} from 'lucide-react'

import type { AdvancedPage } from './AdvancedPages'
import { AnimatedNumber, DestinationGallery, TravelSlideshow, WorkspaceFooter } from './PremiumTravel'

const AdvancedPages = lazy(() => import('./AdvancedPages'))
const PerformanceChart = lazy(() => import('./PerformanceChart'))

const API = import.meta.env.VITE_API_BASE_URL ?? 'http://127.0.0.1:8000'

type Sentiment = 'negative' | 'neutral' | 'positive'

type ModelId =
  | 'distilbert'
  | 'logistic_regression'
  | 'optimized_hybrid'

type Prediction = {
  model_id: ModelId
  model: string
  sentiment: Sentiment
  model_score: number
  probabilities: Record<Sentiment, number>
}

type Metrics = {
  accuracy: number
  macro_f1: number
  weighted_f1: number
  balanced_accuracy: number
}

type ResearchReport = {
  test_records: number
  models: Record<string, Metrics>
}

type Health = {
  status: string
  device: string
  model_artifacts_present: Record<ModelId, boolean>
}

const modelOptions: { id: ModelId; name: string }[] = [
  { id: 'distilbert', name: 'DistilBERT' },
  { id: 'logistic_regression', name: 'Logistic Regression' },
  { id: 'optimized_hybrid', name: 'Optimized Hybrid' },
]

const examples = [
  {
    label: 'Positive',
    text: 'Sri Lanka is a beautiful country with amazing beaches and friendly people.',
  },
  {
    label: 'Negative',
    text: 'The attraction was dirty, overcrowded and disappointing.',
  },
  {
    label: 'Mixed',
    text: 'The scenery was beautiful but the tickets were expensive and the service was poor.',
  },
]

const percentage = (value: number) =>
  `${(value * 100).toFixed(2)}%`

async function api<T>(
  path: string,
  options?: RequestInit,
): Promise<T> {
  const response = await fetch(`${API}${path}`, options)

  if (!response.ok) {
    throw new Error(`API request failed: ${response.status}`)
  }

  return response.json() as Promise<T>
}

function App() {
  const [page, setPage] = useState<
    'dashboard' | 'analyzer' | AdvancedPage
  >('dashboard')

  const [menuOpen, setMenuOpen] = useState(false)

  const [health, setHealth] = useState<Health | null>(null)
  const [report, setReport] = useState<ResearchReport | null>(null)

  const [review, setReview] = useState('')
  const [model, setModel] = useState<ModelId>('distilbert')
  const [result, setResult] = useState<Prediction | null>(null)

  const [loading, setLoading] = useState(false)
  const [error, setError] = useState('')
  const [researchError, setResearchError] = useState('')

  useEffect(() => {
    const controller = new AbortController()

    api<Health>('/api/health', {
      signal: controller.signal,
    })
      .then(setHealth)
      .catch(() => {
        if (!controller.signal.aborted) setHealth(null)
      })

    api<ResearchReport>('/api/research', {
      signal: controller.signal,
    })
      .then(setReport)
      .catch(() => {
        if (!controller.signal.aborted) {
          setResearchError('Research results are unavailable.')
        }
      })

    return () => controller.abort()
  }, [])

  useEffect(() => {
    window.scrollTo(0, 0)
  }, [page])

  async function analyzeReview() {
    if (!review.trim() || loading) return

    setLoading(true)
    setError('')
    setResult(null)

    try {
      const prediction = await api<Prediction>('/api/predict', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ review, model }),
      })

      setResult(prediction)
    } catch (err) {
      setError(
        err instanceof Error
          ? err.message
          : 'Prediction failed.',
      )
    } finally {
      setLoading(false)
    }
  }

  const transformer = report?.models['DistilBERT']

  const chartData = Object.entries(report?.models ?? {}).map(
    ([name, metrics]) => ({
      name,
      Accuracy: Number((metrics.accuracy * 100).toFixed(2)),
      'Macro F1': Number((metrics.macro_f1 * 100).toFixed(2)),
    }),
  )

  return (
    <div className="app-shell">
      <header className={`site-header ${menuOpen ? 'nav-open' : ''}`}>
        <div className="site-header-inner">
        <div className="brand">
          <button className="brand-home" onClick={() => { setPage('dashboard'); setMenuOpen(false); window.scrollTo(0, 0) }} aria-label="Serendib Sense home">
            <img src="/brand/mark.png" alt="" />
            <span className="brand-wordmark">Serendib<em>Sense</em><small>TOURISM INTELLIGENCE</small></span>
          </button>
          <button type="button" className="mobile-nav-toggle" aria-expanded={menuOpen} aria-controls="workspace-navigation" onClick={() => setMenuOpen(open => !open)}>{menuOpen ? 'Close ×' : 'Menu ☰'}</button>
        </div>

        

        <nav id="workspace-navigation" aria-label="Workspace navigation">
          {([
            { id: 'dashboard', label: 'Dashboard', icon: LayoutDashboard },
            { id: 'analyzer', label: 'AI Analyzer', icon: MessageSquare },
            { id: 'batch', label: 'Batch Analysis', icon: Layers },
            { id: 'explain', label: 'Explainable AI', icon: BrainCircuit },
            { id: 'research', label: 'Research', icon: BarChart3 },
            { id: 'models', label: 'Models', icon: Cpu },
          ] as const).map(({ id, label, icon: Icon }) => (
            <button
              key={id}
              className={`nav-item ${page === id ? 'active' : ''}`}
              aria-current={page === id ? "page" : undefined}
              onClick={() => { setPage(id); setMenuOpen(false); window.scrollTo(0, 0) }}
            >
              <Icon size={19} />
              {label}
              <ChevronRight size={15} className="nav-arrow" />
            </button>
          ))}
        </nav>

        </div>
      </header>

      <div className="main-shell">
        <header className="topbar">
          <div className="breadcrumb">
            Workspace <ChevronRight size={14} />
            <span>
              {{
                dashboard: 'Overview',
                analyzer: 'AI Analyzer',
                batch: 'Batch Analysis',
                explain: 'Explainable AI',
                research: 'Research Lab',
                models: 'Model Management',
              }[page]}
            </span>
          </div>

          <div className={`status ${health ? 'online' : 'offline'}`}>
            <span className="status-dot" />
            {health ? 'Service connected' : 'Service unavailable'}
          </div>
        </header>

        <main className="main-content" id="main-content">
          <div className="page-enter" key={page}>
          {page === 'dashboard' && (
            <>
              <section className="travel-hero">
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
                <TravelSlideshow />
              </section>

              <div className="section-heading">
                <div>
                  <h2>Research at a glance</h2>
                  <p>Measured results from the held-out evaluation dataset.</p>
                </div>
                <span className="tag">Held-out evaluation</span>
              </div>

              <section className="metrics-grid">
                <article className="metric-card">
                  <div className="metric-icon teal">
                    <Database size={21} />
                  </div>
                  <span>Test Reviews</span>
                  <strong>
                    <AnimatedNumber value={report?.test_records} />
                  </strong>
                  <small>Held-out dataset</small>
                </article>

                <article className="metric-card">
                  <div className="metric-icon green">
                    <Activity size={21} />
                  </div>
                  <span>Test Accuracy</span>
                  <strong>
                    <AnimatedNumber value={transformer ? transformer.accuracy * 100 : undefined} percent />
                  </strong>
                  <small>DistilBERT</small>
                </article>

                <article className="metric-card">
                  <div className="metric-icon purple">
                    <FlaskConical size={21} />
                  </div>
                  <span>Macro F1 Score</span>
                  <strong>
                    <AnimatedNumber value={transformer ? transformer.macro_f1 * 100 : undefined} percent />
                  </strong>
                  <small>DistilBERT</small>
                </article>

                <article className="metric-card">
                  <div className="metric-icon blue">
                    <BrainCircuit size={21} />
                  </div>
                  <span>Evaluated Models</span>
                  <strong>
                    <AnimatedNumber value={report ? Object.keys(report.models).length : undefined} />
                  </strong>
                  <small>Comparative research</small>
                </article>
              </section>

              <div className="dashboard-details">
              <section className="panel chart-panel">
                <div className="panel-heading">
                  <div>
                    <h2>Model performance comparison</h2>
                    <p>Accuracy and Macro F1 on the same test set</p>
                  </div>
                </div>

                {researchError && (
                  <div className="error">{researchError}</div>
                )}

                {chartData.length > 0 ? (
                  <Suspense fallback={<div className="chart-container"><p>Loading performance chart...</p></div>}>
                    <PerformanceChart data={chartData} />
                  </Suspense>
                ) : (
                  !researchError && <p>Loading research results...</p>
                )}

                <p className="research-note">
                  Evaluation labels are derived from review ratings.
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
              </div>
              <DestinationGallery />
            </>
          )}

          {page === 'analyzer' && (
            <>
              <div className="page-heading">
                <span className="eyebrow">
                  Review intelligence
                </span>
                <h1>Understand a review.</h1>
                <p>
                  Understand the sentiment behind English tourist reviews.
                </p>
              </div>

              <div className="analyzer-grid">
                <section className="panel">
                  <h2>Review analysis</h2>
                  <p>Enter an English tourism review to get started.</p>

                  <label htmlFor="model">AI Model</label>

                  <select
                    id="model"
                    value={model}
                    disabled={loading}
                    onChange={(event) => {
                      setModel(event.target.value as ModelId)
                      setResult(null)
                    }}
                  >
                    {modelOptions.map((option) => (
                      <option
                        key={option.id}
                        value={option.id}
                        disabled={
                          health?.model_artifacts_present[option.id] === false
                        }
                      >
                        {option.name}
                      </option>
                    ))}
                  </select>

                  <label htmlFor="review">Tourist review</label>

                  <textarea
                    id="review"
                    value={review}
                    maxLength={8000}
                    disabled={loading}
                    onChange={(event) => {
                      setReview(event.target.value)
                      setResult(null)
                    }}
                    placeholder="Share a tourism experience..."
                  />

                  <div className="character-count">
                    {review.length.toLocaleString()} / 8,000
                  </div>

                  <div className="examples">
                    {examples.map((example) => (
                      <button
                        key={example.label}
                        disabled={loading}
                        onClick={() => {
                          setReview(example.text)
                          setResult(null)
                        }}
                      >
                        {example.label} example
                      </button>
                    ))}
                  </div>

                  <button
                    className="primary-button full-width"
                    disabled={loading || !review.trim()}
                    onClick={analyzeReview}
                  >
                    <Sparkles size={18} />
                    {loading ? 'Analyzing...' : 'Analyze sentiment'}
                  </button>

                  {error && <div className="error">{error}</div>}
                </section>

                <section className="panel results-panel">
                  <h2>Analysis results</h2>
                  <p>Sentiment classification and probability estimates.</p>

                  {result ? (
                    <>
                      <div className={`sentiment-result ${result.sentiment}`}>
                        <BrainCircuit size={36} />
                        <span>Predicted sentiment</span>
                        <strong>{result.sentiment.toUpperCase()}</strong>
                        <span className="score">
                          {percentage(result.model_score)}
                        </span>
                      </div>

                      {(['positive', 'neutral', 'negative'] as const).map(
                        (label) => (
                          <div key={label} className="probability">
                            <div>
                              <span>{label}</span>
                              <strong>
                                {percentage(result.probabilities[label])}
                              </strong>
                            </div>

                            <div className="probability-track">
                              <div
                                className={`probability-fill ${label}`}
                                style={{
                                  width: percentage(result.probabilities[label]),
                                }}
                              />
                            </div>
                          </div>
                        ),
                      )}

                      <p className="research-note">
                        Model: {result.model}. Scores are probability
                        estimates, not guaranteed correctness.
                      </p>
                    </>
                  ) : (
                    <div className="empty-state">
                      <MessageSquare size={42} strokeWidth={1.4} />
                      <h3>
                        {loading ? 'Processing review...' : 'Ready for analysis'}
                      </h3>
                      <p>
                        Submit a review to view its sentiment and AI scores.
                      </p>
                    </div>
                  )}
                </section>
              </div>
            </>
          )}
          {page !== 'dashboard' && page !== 'analyzer' && (
            <Suspense fallback={<p>Loading workspace...</p>}>
              <AdvancedPages
                page={page}
                onChoose={(selectedModel) => {
                  setModel(selectedModel)
                  setResult(null)
                  setPage('analyzer')
                }}
              />
            </Suspense>
          )}
          </div>
          <WorkspaceFooter />
        </main>
      </div>
    </div>
  )
}

export default App

