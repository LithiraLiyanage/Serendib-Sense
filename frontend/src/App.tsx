import { useEffect, useState } from 'react'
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

import {
  BarChart,
  Bar,
  XAxis,
  YAxis,
  CartesianGrid,
  Tooltip,
  ResponsiveContainer,
  Legend,
} from 'recharts'

import AdvancedPages, { type AdvancedPage } from './AdvancedPages'

const API = 'http://127.0.0.1:8000'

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
      <aside className="sidebar">
        <div className="brand">
          <div className="brand-icon">
            <BrainCircuit size={30} />
          </div>
          <div>
            <strong>Serendib<span>Sense</span></strong>
            <small>TOURISM INTELLIGENCE</small>
          </div>
        </div>

        <div className="nav-label">WORKSPACE</div>

        <nav>
          {([
            { id: 'dashboard', label: 'Dashboard', icon: LayoutDashboard },
            { id: 'analyzer', label: 'AI Analyzer', icon: MessageSquare },
            { id: 'batch', label: 'Batch Analysis', icon: Layers },
            { id: 'explain', label: 'Explainable AI', icon: BrainCircuit },
            { id: 'research', label: 'Research Lab', icon: BarChart3 },
            { id: 'models', label: 'Model Management', icon: Cpu },
          ] as const).map(({ id, label, icon: Icon }) => (
            <button
              key={id}
              className={`nav-item ${page === id ? 'active' : ''}`}
              onClick={() => setPage(id)}
            >
              <Icon size={19} />
              {label}
              <ChevronRight size={15} className="nav-arrow" />
            </button>
          ))}
        </nav>

        <div className="sidebar-bottom">
          <div className="engine-info">
            <div className="engine-icon">
              <BrainCircuit size={24} />
            </div>

            <strong>DistilBERT Engine</strong>
            <p>Fine-tuned neural language model</p>
            <span className="engine-tag">NLP Research v1.0</span>
          </div>

          <p className="copyright">© Serendib Sense AI</p>
        </div>
      </aside>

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
            {health ? 'API Connected' : 'API Unavailable'}
          </div>
        </header>

        <main className="main-content">
          {page === 'dashboard' && (
            <>
              <section className="hero">
                <div className="hero-content">
                  <span className="eyebrow">
                    <Sparkles size={15} />
                    AI RESEARCH PLATFORM
                  </span>

                  <h1>
                    Discover insights.
                    <br />
                    <span>Understand experiences.</span>
                  </h1>

                  <p>
                    Transform Sri Lankan tourism reviews into
                    meaningful insights using machine learning
                    and natural language processing.
                  </p>

                  <button
                    className="primary-button"
                    onClick={() => setPage('analyzer')}
                  >
                    Analyze a review
                    <ArrowRight size={18} />
                  </button>
                </div>

                <div className="hero-art">
                  <div className="orbit orbit-one" />
                  <div className="orbit orbit-two" />
                  <div className="orbit orbit-three" />
                  <BrainCircuit size={105} strokeWidth={1.2} />
                </div>
              </section>

              <div className="section-heading">
                <div>
                  <h2>Research overview</h2>
                  <p>Measured test-set performance</p>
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
                    {report?.test_records.toLocaleString() ?? '—'}
                  </strong>
                  <small>Held-out dataset</small>
                </article>

                <article className="metric-card">
                  <div className="metric-icon green">
                    <Activity size={21} />
                  </div>
                  <span>Test Accuracy</span>
                  <strong>
                    {transformer ? percentage(transformer.accuracy) : '—'}
                  </strong>
                  <small>DistilBERT</small>
                </article>

                <article className="metric-card">
                  <div className="metric-icon purple">
                    <FlaskConical size={21} />
                  </div>
                  <span>Macro F1 Score</span>
                  <strong>
                    {transformer ? percentage(transformer.macro_f1) : '—'}
                  </strong>
                  <small>DistilBERT</small>
                </article>

                <article className="metric-card">
                  <div className="metric-icon blue">
                    <BrainCircuit size={21} />
                  </div>
                  <span>Evaluated Models</span>
                  <strong>
                    {report ? Object.keys(report.models).length : '—'}
                  </strong>
                  <small>Comparative research</small>
                </article>
              </section>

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
                  <div className="chart-container">
                    <ResponsiveContainer width="100%" height="100%">
                      <BarChart
                        data={chartData}
                        margin={{ top: 15, right: 15, left: 0, bottom: 15 }}
                      >
                        <CartesianGrid
                          stroke="#233638"
                          strokeDasharray="3 3"
                          vertical={false}
                        />
                        <XAxis
                          dataKey="name"
                          tick={{ fill: '#9bb1b2', fontSize: 11 }}
                          axisLine={false}
                          tickLine={false}
                        />
                        <YAxis
                          domain={[0, 100]}
                          tick={{ fill: '#9bb1b2', fontSize: 11 }}
                          tickFormatter={(value) => `${value}%`}
                        />
                        <Tooltip
                          cursor={{ fill: '#203637' }}
                          contentStyle={{
                            background: '#132528',
                            border: '1px solid #345457',
                            borderRadius: 10,
                          }}
                        />
                        <Legend />
                        <Bar
                          dataKey="Accuracy"
                          fill="#2dd4bf"
                          radius={[6, 6, 0, 0]}
                        />
                        <Bar
                          dataKey="Macro F1"
                          fill="#818cf8"
                          radius={[6, 6, 0, 0]}
                        />
                      </BarChart>
                    </ResponsiveContainer>
                  </div>
                ) : (
                  !researchError && <p>Loading research results...</p>
                )}

                <p className="research-note">
                  Evaluation labels are derived from review ratings.
                </p>
              </section>
            </>
          )}

          {page === 'analyzer' && (
            <>
              <div className="page-heading">
                <span className="eyebrow">
                  <Sparkles size={15} /> NATURAL LANGUAGE PROCESSING
                </span>
                <h1>AI Sentiment Analyzer</h1>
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
                      <BrainCircuit size={58} strokeWidth={1} />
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
            <AdvancedPages
              page={page}
              onChoose={(selectedModel) => {
                setModel(selectedModel)
                setResult(null)
                setPage('analyzer')
              }}
            />
          )}
        </main>
      </div>
    </div>
  )
}

export default App
