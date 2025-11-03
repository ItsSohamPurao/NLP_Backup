import React, { useEffect, useState } from 'react'
import Graph from './Graph'
import Graph3D from './Graph3D'

const API = 'http://localhost:8000'

export default function App(){
  const [metric, setMetric] = useState('cosine')
  const [concepts, setConcepts] = useState([])
  const [selected, setSelected] = useState(null)
  const [query, setQuery] = useState('')
  const [results, setResults] = useState([])
  const [view, setView] = useState('graph2d') // 'graph2d', 'graph3d', or 'list'
  const [nodePopup, setNodePopup] = useState(null) // For showing node details popup
  const [graphData, setGraphData] = useState(null) // Store current graph data

  useEffect(()=>{
    fetch(`${API}/concepts`).then(r=>r.json()).then(setConcepts)
  },[])

  // Fetch graph data when metric changes
  useEffect(()=>{
    const endpoint = view === 'graph3d' ? 'graph3d' : 'graph'
    fetch(`${API}/${endpoint}?metric=${metric}`)
      .then(r=>r.json())
      .then(setGraphData)
  }, [metric, view])

  const onSearch = async (e)=>{
    e.preventDefault()
    const res = await fetch(`${API}/search`, {method:'POST', headers:{'Content-Type':'application/json'}, body: JSON.stringify({q: query})})
    setResults(await res.json())
  }

  const handleNodeClick = (nodeId) => {
    setNodePopup(nodeId)  // Show popup
    setSelected(nodeId)    // Also open in right drawer
  }

  return (
    <div className="app">
      <header>
        <h1>NLP Learner</h1>
        <div className="controls">
          <div className="view-toggle">
            <button className={view==='graph2d'?'active':''} onClick={()=>setView('graph2d')}>2D Graph</button>
            <button className={view==='graph3d'?'active':''} onClick={()=>setView('graph3d')}>3D Graph</button>
            <button className={view==='list'?'active':''} onClick={()=>setView('list')}>List View</button>
          </div>
          <label>Metric:&nbsp;
            <select value={metric} onChange={e=>setMetric(e.target.value)}>
              <option value="cosine">Cosine (Best for Text)</option>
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
        <nav className="concept-sidebar">
          <h3>All Concepts ({concepts.length})</h3>
          <div className="concept-list">
            {concepts.map(c => (
              <div
                key={c.id}
                className={`concept-item ${selected === c.id ? 'selected' : ''}`}
                onClick={() => setSelected(c.id)}
              >
                <div className="concept-title">{c.title}</div>
                <div className="concept-summary">{c.summary}</div>
              </div>
            ))}
          </div>
        </nav>

        <div className="main-content">
          {view === 'graph2d' ? (
            <Graph metric={metric} onSelect={handleNodeClick} />
          ) : view === 'graph3d' ? (
            <Graph3D metric={metric} onSelect={handleNodeClick} />
          ) : (
            <div className="list-view">
              <h2>All NLP Concepts</h2>
              <div className="concepts-grid">
                {concepts.map(c => (
                  <div key={c.id} className="concept-card" onClick={() => setSelected(c.id)}>
                    <h3>{c.title}</h3>
                    <p>{c.summary}</p>
                  </div>
                ))}
              </div>
            </div>
          )}
        </div>

        <aside className={selected? 'drawer open':'drawer'}>
          {selected ? <Concept id={selected} onClose={()=>setSelected(null)} /> : <p>Select a concept…</p>}
          {results.length>0 && (
            <div className="search-results">
              <h3>Search Results</h3>
              <ul>
                {results.map(r=> (<li key={r.id} onClick={()=>setSelected(r.id)}>{r.title} <small>{r.score.toFixed(2)}</small></li>))}
              </ul>
            </div>
          )}
        </aside>

        {nodePopup && graphData && (
          <NodePopup
            nodeId={nodePopup}
            graphData={graphData}
            onClose={()=>setNodePopup(null)}
            onOpenFull={(id)=>{setNodePopup(null); setSelected(id)}}
          />
        )}
      </main>
    </div>
  )
}

function NodePopup({nodeId, graphData, onClose, onOpenFull}) {
  const [concept, setConcept] = useState(null)

  useEffect(()=>{
    fetch(`${API}/concepts/${nodeId}`)
      .then(r=>r.json())
      .then(setConcept)
  }, [nodeId])

  if (!concept) return null

  // Find connections for this node
  const connections = graphData.edges
    .filter(e => e.from === nodeId || e.to === nodeId)
    .map(e => {
      const connectedId = e.from === nodeId ? e.to : e.from
      const connectedNode = graphData.nodes.find(n => n.id === connectedId)
      return {
        id: connectedId,
        label: connectedNode?.label || connectedId,
        weight: e.weight
      }
    })
    .sort((a, b) => a.weight - b.weight) // Sort by distance (closest first)

  return (
    <div className="node-popup-overlay" onClick={onClose}>
      <div className="node-popup" onClick={e => e.stopPropagation()}>
        <button className="popup-close" onClick={onClose}>×</button>

        <h2>{concept.title}</h2>

        <div className="popup-section">
          <p>{concept.summary}</p>
        </div>

        {connections.length > 0 && (
          <div className="popup-section">
            <h3>Connected Concepts ({connections.length})</h3>
            <div className="connections-list">
              {connections.map(conn => (
                <div
                  key={conn.id}
                  className="connection-item"
                  onClick={() => {
                    onOpenFull(conn.id)
                    onClose()
                  }}
                >
                  <span className="connection-label">{conn.label}</span>
                  <span className="connection-weight">
                    {conn.weight.toFixed(3)}
                  </span>
                </div>
              ))}
            </div>
          </div>
        )}
      </div>
    </div>
  )
}

function Concept({id, onClose}){
  const [data, setData] = useState(null)
  const [inputs, setInputs] = useState({})
  const [demoResult, setDemoResult] = useState(null)
  const [loading, setLoading] = useState(false)

  useEffect(()=>{
    fetch(`${API}/concepts/${id}`).then(r=>r.json()).then(d=>{
      setData(d)
      // Initialize inputs from demo.inputs
      if(d.demo?.inputs){
        const initInputs = {}
        Object.keys(d.demo.inputs).forEach(key=>{
          initInputs[key] = typeof d.demo.inputs[key] === 'string' ? d.demo.inputs[key] : ''
        })
        setInputs(initInputs)
      }
      setDemoResult(null)
    })
  },[id])

  const runDemo = async (e) => {
    e.preventDefault()
    setLoading(true)
    setDemoResult(null)
    try {
      const res = await fetch(`${API}/demo/${id}`, {
        method: 'POST',
        headers: {'Content-Type': 'application/json'},
        body: JSON.stringify({inputs})
      })
      const result = await res.json()
      setDemoResult(result)
    } catch(err) {
      setDemoResult({success: false, error: err.message})
    }
    setLoading(false)
  }

  if(!data) return <p>Loading…</p>

  return (
    <div className="concept">
      <button className="close" onClick={onClose}>×</button>
      <h2>{data.title}</h2>
      <div dangerouslySetInnerHTML={{__html: data.tutorial}} />

      {data.demo?.inputs && (
        <div className="demo-section">
          <h3>Try It Yourself</h3>
          <form onSubmit={runDemo}>
            {Object.entries(data.demo.inputs).map(([key, placeholder])=>(
              <div key={key} className="input-group">
                <label>{key}:</label>
                <input
                  type="text"
                  value={inputs[key] || ''}
                  onChange={e=>setInputs({...inputs, [key]: e.target.value})}
                  placeholder={placeholder}
                />
              </div>
            ))}
            <button type="submit" disabled={loading}>
              {loading ? 'Running...' : 'Run Demo'}
            </button>
          </form>

          {demoResult && (
            <div className={`demo-result ${demoResult.success ? 'success' : 'error'}`}>
              <h4>{demoResult.success ? 'Result:' : 'Error:'}</h4>
              {demoResult.success ? (
                <pre>{demoResult.result}</pre>
              ) : (
                <pre>{demoResult.error}</pre>
              )}
            </div>
          )}
        </div>
      )}

      {data.code?.python && (
        <details>
          <summary>Python Example</summary>
          <pre><code>{data.code.python}</code></pre>
        </details>
      )}
    </div>
  )
}
