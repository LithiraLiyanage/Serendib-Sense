import { useEffect, useState } from 'react'
import {
  BrainCircuit,
  Cpu,
  Download,
  FlaskConical,
  Layers,
  Sparkles,
} from 'lucide-react'

const API = import.meta.env.VITE_API_BASE_URL ?? 'http://127.0.0.1:8000'

export type AdvancedPage =
  | 'batch'
  | 'explain'
  | 'research'
  | 'models'

type ModelId =
  | 'distilbert'
  | 'logistic_regression'
  | 'optimized_hybrid'

type Sentiment = 'positive' | 'neutral' | 'negative'

type Prediction = {
  model: string
  sentiment: Sentiment
  model_score: number
  probabilities: Record<Sentiment, number>
}

type BatchResult = {
  total_reviews: number
  summary: Record<Sentiment, number>
  predictions: Prediction[]
}

type Feature = {
  feature: string
  contribution: number
}

type Explanation = {
  model: string
  sentiment: Sentiment
  runner_up: Sentiment
  model_score: number
  matched_features: number
  decision_margin: number
  supporting_features: Feature[]
  opposing_features: Feature[]
}

type ModelMetrics = {
  accuracy: number
  macro_f1: number
  weighted_f1: number
  balanced_accuracy: number
  confusion_matrix: number[][]
}

type ResearchReport = {
  test_records: number
  labels: Sentiment[]
  models: Record<string, ModelMetrics>
}

type ModelCatalog = {
  default_model: ModelId
  models: {
    id: ModelId
    name: string
    artifacts_present: boolean
  }[]
}

const modelOptions: { id: ModelId; name: string }[] = [
  { id: 'distilbert', name: 'DistilBERT' },
  { id: 'logistic_regression', name: 'Logistic Regression' },
  { id: 'optimized_hybrid', name: 'Optimized Hybrid' },
]

const pct = (value: number) =>
  `${(value * 100).toFixed(2)}%`

async function request<T>(
  path: string,
  options?: RequestInit,
): Promise<T> {
  const response = await fetch(`${API}${path}`, options)

  if (!response.ok) {
    throw new Error(`API request failed: ${response.status}`)
  }

  return response.json() as Promise<T>
}

function post<T>(path: string, body: object) {
  return request<T>(path, {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json',
    },
    body: JSON.stringify(body),
  })
}

// BATCH REVIEW ANALYZER

function BatchAnalyzer() {
  const [text, setText] = useState('')
  const [model, setModel] = useState<ModelId>('distilbert')
  const [result, setResult] = useState<BatchResult | null>(null)
  const [completedReviews, setCompletedReviews] = useState<string[]>([])
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState('')

  const reviews = text
    .split('\n')
    .map((line) => line.trim())
    .filter(Boolean)

  async function analyze() {
    setError('')
    setResult(null)

    if (reviews.length < 1 || reviews.length > 32) {
      setError('Enter between 1 and 32 reviews.')
      return
    }

    if (reviews.some((review) => review.length > 8000)) {
      setError('Each review must have at most 8,000 characters.')
      return
    }

    setLoading(true)

    try {
      const response = await post<BatchResult>(
        '/api/batch-predict',
        { reviews, model },
      )

      setResult(response)
      setCompletedReviews([...reviews])
    } catch (err) {
      setError(
        err instanceof Error ? err.message : 'Analysis failed.',
      )
    } finally {
      setLoading(false)
    }
  }

  function exportCSV() {
    if (!result) return

    function cell(value: string) {
      const safe = /^[\s]*[=+\-@]/.test(value)
        ? `'${value}`
        : value

      return `"${safe.replace(/"/g, '""')}"`
    }

    const csv = [
      'review,model,sentiment,model_score',
      ...result.predictions.map((prediction, index) =>
        [
          cell(completedReviews[index]),
          cell(prediction.model),
          cell(prediction.sentiment),
          prediction.model_score,
        ].join(','),
      ),
    ].join('\r\n')

    const url = URL.createObjectURL(
      new Blob([csv], { type: 'text/csv;charset=utf-8;' }),
    )

    const link = document.createElement('a')
    link.href = url
    link.download = 'serendib_batch_results.csv'
    link.click()

    setTimeout(() => URL.revokeObjectURL(url), 1000)
  }

  return (
    <>
      <div className="page-heading">
        <span className="eyebrow">
          <Layers size={16} /> BULK INTELLIGENCE
        </span>
        <h1>Batch Review Analyzer</h1>
        <p>Analyze up to 32 tourism reviews in one request.</p>
      </div>

      <section className="panel">
        <label htmlFor="batch-model">Select AI model</label>

        <select
          id="batch-model"
          value={model}
          disabled={loading}
          onChange={(e) => {
            setModel(e.target.value as ModelId)
            setResult(null)
          }}
        >
          {modelOptions.map((option) => (
            <option key={option.id} value={option.id}>
              {option.name}
            </option>
          ))}
        </select>

        <label htmlFor="batch-reviews">
          Reviews — one review per line
        </label>

        <textarea
          id="batch-reviews"
          className="batch-input"
          placeholder="Enter or paste your reviews here..."
          value={text}
          disabled={loading}
          onChange={(e) => {
            setText(e.target.value)
            setResult(null)
          }}
        />

        <div className="character-count">
          {reviews.length} / 32 reviews
        </div>

        <button
          className="primary-button"
          disabled={
            loading ||
            reviews.length === 0 ||
            reviews.length > 32
          }
          onClick={analyze}
        >
          <Sparkles size={18} />
          {loading ? 'Analyzing reviews...' : 'Analyze all reviews'}
        </button>

        {error && <div className="error">{error}</div>}
      </section>

      {result && (
        <>
          <section className="advanced-metrics">
            {(['positive', 'neutral', 'negative'] as const).map(
              (label) => (
                <article className="panel" key={label}>
                  <span className={`sentiment-label ${label}`}>
                    {label}
                  </span>
                  <h1 className="advanced-number">
                    {result.summary[label]}
                  </h1>
                </article>
              ),
            )}
          </section>

          <section className="panel advanced-section">
            <div className="panel-heading">
              <h2>Analysis results</h2>

              <button className="primary-button" onClick={exportCSV}>
                <Download size={16} /> Export CSV
              </button>
            </div>

            <div className="table-scroll">
              <table className="data-table">
                <thead>
                  <tr>
                    <th>Review</th>
                    <th>Sentiment</th>
                    <th>Model score</th>
                  </tr>
                </thead>

                <tbody>
                  {result.predictions.map((prediction, index) => (
                    <tr key={index}>
                      <td>{completedReviews[index]}</td>
                      <td>
                        <span
                          className={`sentiment-label ${prediction.sentiment}`}
                        >
                          {prediction.sentiment}
                        </span>
                      </td>
                      <td>{pct(prediction.model_score)}</td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          </section>
        </>
      )}
    </>
  )
}

// EXPLAINABLE AI

function ExplainabilityLab() {
  const [review, setReview] = useState('')
  const [result, setResult] = useState<Explanation | null>(null)
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState('')

  async function explain() {
    setLoading(true)
    setError('')
    setResult(null)

    try {
      setResult(
        await post<Explanation>('/api/explain', {
          review,
          top_k: 8,
        }),
      )
    } catch (err) {
      setError(
        err instanceof Error ? err.message : 'Explanation failed.',
      )
    } finally {
      setLoading(false)
    }
  }

  return (
    <>
      <div className="page-heading">
        <span className="eyebrow">
          <BrainCircuit size={16} /> INTERPRETABLE MACHINE LEARNING
        </span>
        <h1>Explainable AI</h1>
        <p>Explore the features influencing Logistic Regression predictions.</p>
      </div>

      <section className="panel">
        <label htmlFor="xai-review">Tourist review</label>

        <textarea
          id="xai-review"
          maxLength={8000}
          value={review}
          disabled={loading}
          onChange={(e) => {
            setReview(e.target.value)
            setResult(null)
          }}
          placeholder="Enter an English review..."
        />

        <button
          className="primary-button"
          disabled={loading || !review.trim()}
          onClick={explain}
        >
          <BrainCircuit size={18} />
          {loading ? 'Generating explanation...' : 'Explain prediction'}
        </button>

        {error && <div className="error">{error}</div>}

        <p className="research-note">
          This explanation applies specifically to Logistic Regression,
          not DistilBERT.
        </p>
      </section>

      {result && (
        <>
          <section className="panel advanced-section">
            <span className={`sentiment-label ${result.sentiment}`}>
              {result.sentiment}
            </span>

            <h1 className="advanced-number">
              {pct(result.model_score)}
            </h1>

            <p>
              Alternative class: {result.runner_up} ·
              Matched features: {result.matched_features} ·
              Decision margin: {result.decision_margin.toFixed(4)}
            </p>
          </section>

          <div className="analyzer-grid advanced-section">
            {[
              {
                title: 'Supporting features',
                features: result.supporting_features,
                color: 'positive',
              },
              {
                title: 'Opposing features',
                features: result.opposing_features,
                color: 'negative',
              },
            ].map((group) => (
              <section className="panel" key={group.title}>
                <h2>{group.title}</h2>

                {group.features.length === 0 && (
                  <p>No matching features found.</p>
                )}

                {group.features.map((feature) => (
                  <div className="feature-row" key={feature.feature}>
                    <span>{feature.feature}</span>
                    <strong className={`sentiment-label ${group.color}`}>
                      {feature.contribution.toFixed(4)}
                    </strong>
                  </div>
                ))}
              </section>
            ))}
          </div>
        </>
      )}
    </>
  )
}

// RESEARCH LAB

function ResearchLab() {
  const [report, setReport] = useState<ResearchReport | null>(null)
  const [error, setError] = useState('')

  useEffect(() => {
    const controller = new AbortController()

    request<ResearchReport>('/api/research', {
      signal: controller.signal,
    })
      .then(setReport)
      .catch(() => {
        if (!controller.signal.aborted) {
          setError('Research report unavailable.')
        }
      })

    return () => controller.abort()
  }, [])

  return (
    <>
      <div className="page-heading">
        <span className="eyebrow">
          <FlaskConical size={16} /> RESEARCH & EXPERIMENTS
        </span>
        <h1>Research Lab</h1>
        <p>
          Comparative evaluation using the same held-out test dataset.
        </p>
      </div>

      {error && <div className="error">{error}</div>}

      {!report && !error && <p>Loading research report...</p>}

      {report && (
        <>
          <section className="panel">
            <h2>Model Performance</h2>
            <p>{report.test_records.toLocaleString()} test reviews</p>

            <div className="table-scroll">
              <table className="data-table">
                <thead>
                  <tr>
                    <th>Model</th>
                    <th>Accuracy</th>
                    <th>Macro F1</th>
                    <th>Weighted F1</th>
                    <th>Balanced Accuracy</th>
                  </tr>
                </thead>

                <tbody>
                  {Object.entries(report.models).map(([name, metrics]) => (
                    <tr key={name}>
                      <td>{name}</td>
                      <td>{pct(metrics.accuracy)}</td>
                      <td>{pct(metrics.macro_f1)}</td>
                      <td>{pct(metrics.weighted_f1)}</td>
                      <td>{pct(metrics.balanced_accuracy)}</td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>

            <p className="research-note">
              Labels originate from review ratings, not independent human annotations.
            </p>
          </section>

          {Object.entries(report.models).map(([name, metrics]) => (
            <section className="panel advanced-section" key={name}>
              <h2>{name} — Confusion Matrix</h2>
              <p>Rows: actual rating-derived labels. Columns: predictions.</p>

              <div className="table-scroll">
                <table className="data-table confusion">
                  <thead>
                    <tr>
                      <th>Actual / Predicted</th>
                      {report.labels.map((label) => (
                        <th key={label}>{label}</th>
                      ))}
                    </tr>
                  </thead>

                  <tbody>
                    {metrics.confusion_matrix.map((row, rowIndex) => (
                      <tr key={rowIndex}>
                        <th>{report.labels[rowIndex]}</th>

                        {row.map((value, columnIndex) => (
                          <td
                            key={columnIndex}
                            className={
                              rowIndex === columnIndex ? 'correct-cell' : ''
                            }
                          >
                            {value.toLocaleString()}
                          </td>
                        ))}
                      </tr>
                    ))}
                  </tbody>
                </table>
              </div>
            </section>
          ))}
        </>
      )}
    </>
  )
}

// MODEL MANAGEMENT

function ModelManagement({
  onChoose,
}: {
  onChoose: (model: ModelId) => void
}) {
  const [catalog, setCatalog] = useState<ModelCatalog | null>(null)
  const [error, setError] = useState('')

  useEffect(() => {
    const controller = new AbortController()

    request<ModelCatalog>('/api/models', {
      signal: controller.signal,
    })
      .then(setCatalog)
      .catch(() => {
        if (!controller.signal.aborted) {
          setError('Could not load model availability.')
        }
      })

    return () => controller.abort()
  }, [])

  return (
    <>
      <div className="page-heading">
        <span className="eyebrow">
          <Cpu size={16} /> MODEL REGISTRY
        </span>
        <h1>Model Management</h1>
        <p>Choose a trained sentiment classification model.</p>
      </div>

      {error && <div className="error">{error}</div>}

      {!catalog && !error && <p>Checking model files...</p>}

      <div className="advanced-metrics">
        {catalog?.models.map((model) => (
          <article className="panel model-card" key={model.id}>
            <div className="metric-icon teal">
              <BrainCircuit size={22} />
            </div>

            <h2>{model.name}</h2>

            <span
              className={`sentiment-label ${model.artifacts_present ? 'positive' : 'negative'}`}
            >
              {model.artifacts_present ? 'Files available' : 'Files unavailable'}
            </span>

            {catalog.default_model === model.id && (
              <span className="tag">Default model</span>
            )}

            <button
              className="primary-button"
              disabled={!model.artifacts_present}
              onClick={() => onChoose(model.id)}
            >
              Use model
            </button>
          </article>
        ))}
      </div>
    </>
  )
}

export default function AdvancedPages({
  page,
  onChoose,
}: {
  page: AdvancedPage
  onChoose: (model: ModelId) => void
}) {
  if (page === 'batch') return <BatchAnalyzer />
  if (page === 'explain') return <ExplainabilityLab />
  if (page === 'research') return <ResearchLab />

  return <ModelManagement onChoose={onChoose} />
}