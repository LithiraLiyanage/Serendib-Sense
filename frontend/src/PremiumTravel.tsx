import { useEffect, useState } from 'react'
import { photos, type TravelPhoto } from './premiumPhotos'

function Photo({ photo, eager = false }: { photo: TravelPhoto; eager?: boolean }) {
  const [attempt, setAttempt] = useState(0)
  const sources = [`/brand/${photo.id}.jpg`, photo.remote, photo.original]
  return attempt < sources.length ? (
    <img className="travel-photo" src={sources[attempt]} alt={photo.title} loading={eager ? 'eager' : 'lazy'} decoding="async" style={{ objectPosition: photo.position }} onError={() => setAttempt(n => n + 1)} />
  ) : <div className="photo-placeholder" role="img" aria-label={`${photo.title} — photo unavailable`}><span>Photography unavailable</span></div>
}

function Credit({ photo }: { photo: TravelPhoto }) {
  return <span className="photo-credit"><a href={photo.source} target="_blank" rel="noreferrer">{photo.author}</a> · <a href={photo.licenseUrl} target="_blank" rel="noreferrer">{photo.license}</a></span>
}

export function TravelSlideshow() {
  const [slide, setSlide] = useState<{ index: number; previous: number | null }>({ index: 0, previous: null })
  const index = slide.index
  function choose(next: number) {
    setSlide(old => next === old.index ? old : { index: next, previous: old.index })
  }
  function move(delta: number) {
    setSlide(old => ({ index: (old.index + delta + photos.length) % photos.length, previous: old.index }))
  }
  const [playing, setPlaying] = useState(() => !window.matchMedia('(prefers-reduced-motion: reduce)').matches)
  const [hover, setHover] = useState(false)
  const [focused, setFocused] = useState(false)
  useEffect(() => {
    const query = window.matchMedia('(prefers-reduced-motion: reduce)')
    const change = (e: MediaQueryListEvent) => { if (e.matches) setPlaying(false) }
    query.addEventListener('change', change)
    return () => query.removeEventListener('change', change)
  }, [])
  useEffect(() => {
    if (!playing || hover || focused) return
    const timer = window.setInterval(() => setSlide(old => ({ index: (old.index + 1) % photos.length, previous: old.index })), 6500)
    return () => window.clearInterval(timer)
  }, [playing, hover, focused])
  const photo = photos[index]
  return (
    <section className="premium-slideshow" aria-label="Sri Lankan travel photography" aria-roledescription="carousel" onMouseEnter={() => setHover(true)} onMouseLeave={() => setHover(false)} onFocusCapture={() => setFocused(true)} onBlurCapture={e => { if (!e.currentTarget.contains(e.relatedTarget)) setFocused(false) }}>
      {slide.previous !== null && <div className="premium-previous" aria-hidden="true" key={`previous-${slide.previous}`}><Photo photo={photos[slide.previous]} eager /></div>}
      <figure className="premium-slide" key={photo.id}>
        <Photo photo={photo} eager />
        <figcaption><span className="slide-kicker">{photo.category} / Sri Lanka</span><strong>{photo.title}</strong><Credit photo={photo} /></figcaption>
      </figure>
      <div className="slide-controls">
        <span className="slide-index">{String(index + 1).padStart(2, '0')} / {String(photos.length).padStart(2, '0')}</span>
        <div className="slide-buttons">
          <button type="button" aria-label="Previous photograph" onClick={() => move(-1)}>←</button>
          <button type="button" aria-label={playing ? 'Pause slideshow' : 'Play slideshow'} aria-pressed={!playing} onClick={() => setPlaying(p => !p)}>{playing ? 'Ⅱ' : '▶'}</button>
          <button type="button" aria-label="Next photograph" onClick={() => move(1)}>→</button>
        </div>
      </div>
      <div className="slide-dots" aria-label="Choose photograph">{photos.map((p, i) => <button type="button" key={p.id} aria-label={`Show ${p.title}`} aria-current={i === index ? 'true' : undefined} onClick={() => choose(i)} />)}</div>
    </section>
  )
}

export function AnimatedNumber({ value, percent = false }: { value?: number; percent?: boolean }) {
  const [display, setDisplay] = useState(0)
  useEffect(() => {
    if (value === undefined) return
    let frame = 0
    const start = performance.now()
    const reduced = window.matchMedia('(prefers-reduced-motion: reduce)').matches
    const tick = (now: number) => {
      const t = reduced ? 1 : Math.min((now - start) / 850, 1)
      setDisplay(value * (1 - Math.pow(1 - t, 3)))
      if (t < 1) frame = requestAnimationFrame(tick)
    }
    frame = requestAnimationFrame(tick)
    return () => cancelAnimationFrame(frame)
  }, [value])
  const format = (n: number) => percent ? `${n.toFixed(2)}%` : Math.round(n).toLocaleString()
  return value === undefined ? <>—</> : <><span className="sr-only">{format(value)}</span><span aria-hidden="true">{format(display)}</span></>
}

export function DestinationGallery() {
  const [expanded, setExpanded] = useState(false)
  return <section className="destination-gallery" aria-labelledby="gallery-title">
    <div className="section-heading"><div><span className="eyebrow">Beyond the numbers</span><h2 id="gallery-title">An island of experiences</h2><p>Photography from across Sri Lanka. Illustrative destinations, not destination-level sentiment scores.</p></div><button type="button" className="secondary-button" aria-expanded={expanded} onClick={() => setExpanded(s => !s)}>{expanded ? 'Show fewer' : 'View all 8 destinations'} <span aria-hidden="true">{expanded ? '−' : '+'}</span></button></div>
    <div className="gallery-grid">{photos.slice(0, expanded ? photos.length : 4).map(photo => <figure key={photo.id} className="gallery-card"><div className="gallery-image"><Photo photo={photo} /></div><figcaption><span>{photo.category}</span><h3>{photo.title}</h3><Credit photo={photo} /></figcaption></figure>)}</div>
  </section>
}

export function WorkspaceFooter() {
  return <footer className="workspace-footer premium-footer"><div className="footer-identity"><img src="/brand/mark.png" alt="" /><div><strong>SerendibSense</strong><p>Sri Lankan Tourism Intelligence · Research edition</p></div></div><div className="footer-links"><a href="https://github.com/LithiraLiyanage/Serendib-Sense" target="_blank" rel="noreferrer">Project repository ↗</a><a href="https://github.com/LithiraLiyanage" target="_blank" rel="noreferrer">Developer ↗</a><a href="https://commons.wikimedia.org/" target="_blank" rel="noreferrer">Photography: Wikimedia Commons ↗</a></div></footer>
}
