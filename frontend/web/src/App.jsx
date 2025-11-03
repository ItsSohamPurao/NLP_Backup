import React, { useEffect, useState } from 'react'
import Graph from './Graph'

const API = 'http://localhost:8000'

export default function App(){
  const [metric, setMetric] = useState('euclidean')
  const [concepts, setConcepts] = useState([])
  const [selected, setSelected] = useState(null)
  const [query, setQuery] = useState('')
  const [results, setResults] = useState([])

  useEffect(()=>{
    fetch(`${API}/concepts`).then(r=>r.json()).then(setConcepts)
  },[])

  const onSearch = async (e)=>{
    e.preventDefault()
    const res = await fetch(`${API}/search`, {method:'POST', headers:{'Content-Type':'application/json'}, body: JSON.stringify({q: query})})
    setResults(await res.json())
  }

  return (
    <div className="app">
      <header>
        <h1>NLP Learner</h1>
        <div className="controls">
          <label>Metric:&nbsp;
            <select value={metric} onChange={e=>setMetric(e.target.value)}>
              <option value="euclidean">Euclidean</option>
              <option value="manhattan">Manhattan</option>
              <option value="hamming">Hamming</option>
            </select>
          </label>
          <form onSubmit={onSearch} className="search">
            <input value={query} onChange={e=>setQuery(e.target.value)} placeholder="Search concepts" />
            <button>Search</button>
          </form>
        </div>
      </header>

      <main>
        <Graph metric={metric} onSelect={setSelected} />
        <aside className={selected? 'drawer open':'drawer'}>
          {selected ? <Concept id={selected} onClose={()=>setSelected(null)} /> : <p>Select a node…</p>}
          {results.length>0 && (
            <div className="search-results">
              <h3>Search Results</h3>
              <ul>
                {results.map(r=> (<li key={r.id} onClick={()=>setSelected(r.id)}>{r.title} <small>{r.score.toFixed(2)}</small></li>))}
              </ul>
            </div>
          )}
        </aside>
      </main>
    </div>
  )
}

function Concept({id, onClose}){
  const [data, setData] = useState(null)
  useEffect(()=>{ fetch(`${API}/concepts/${id}`).then(r=>r.json()).then(setData) },[id])
  if(!data) return <p>Loading…</p>
  return (
    <div className="concept">
      <button className="close" onClick={onClose}>×</button>
      <h2>{data.title}</h2>
      <div dangerouslySetInnerHTML={{__html: data.tutorial}} />
      {data.code?.python && (
        <details>
          <summary>Python Example</summary>
          <pre><code>{data.code.python}</code></pre>
        </details>
      )}
    </div>
  )
}
