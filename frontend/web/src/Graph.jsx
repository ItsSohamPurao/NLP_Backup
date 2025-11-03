import React, { useEffect, useRef, useState } from 'react'
import { Network } from 'vis-network/standalone'

const API = 'http://localhost:8000'

// Generate unique color for each node
const getUniqueColor = (index, total) => {
  // Use HSL color space for evenly distributed colors
  const hue = (index * 360 / total) % 360
  const saturation = 70 + (index % 3) * 10 // 70-90% saturation
  const lightness = 50 + (index % 2) * 10 // 50-60% lightness
  return `hsl(${hue}, ${saturation}%, ${lightness}%)`
}

export default function Graph({metric, onSelect}){
  const ref = useRef(null)
  const networkRef = useRef(null)
  const [error, setError] = useState(null)
  const [loading, setLoading] = useState(true)

  useEffect(()=>{
    try {
      const container = ref.current
      if (!container) {
        console.error('Container not found')
        return
      }

      console.log('Initializing network...')
      networkRef.current = new Network(container, {nodes: [], edges: []}, {
        nodes: {
          shape: 'dot',
          size: 16,
          font: {size: 12, color: '#333'},
          borderWidth: 2,
          shadow: true,
          chosen: {
            node: function(values, id, selected, hovering) {
              values.borderWidth = 3
            }
          }
        },
        edges: {
          smooth: {
            type: 'continuous'
          },
          color: {
            color: '#848484',
            highlight: '#ff0000'
          }
        },
        physics: {
          stabilization: {
            iterations: 200
          },
          barnesHut: {
            gravitationalConstant: -2000,
            springConstant: 0.001,
            springLength: 200
          }
        },
        interaction: {
          hover: true,
          tooltipDelay: 200
        }
      })

      networkRef.current.on('click', params=>{
        if(params.nodes?.length){
          onSelect(params.nodes[0])
        }
      })

      console.log('Network initialized successfully')
      setLoading(false)

      return ()=> {
        if (networkRef.current) {
          networkRef.current.destroy()
        }
      }
    } catch (err) {
      console.error('Error initializing network:', err)
      setError(err.message)
      setLoading(false)
    }
  },[])

  useEffect(()=>{
    if (!networkRef.current) return

    console.log(`Fetching graph data for metric: ${metric}`)
    setLoading(true)

    fetch(`${API}/graph?metric=${metric}`)
      .then(r => {
        if (!r.ok) throw new Error(`HTTP error! status: ${r.status}`)
        return r.json()
      })
      .then(g => {
        console.log(`Received graph data: ${g.nodes?.length} nodes, ${g.edges?.length} edges`)

        const nodes = g.nodes.map((n, idx) => {
          const color = getUniqueColor(idx, g.nodes.length)
          return {
            id: n.id,
            label: n.label,
            group: n.group,
            title: n.label,
            color: {
              background: color,
              border: color,
              highlight: {
                background: color,
                border: '#000000'
              }
            }
          }
        })

        const edges = g.edges.map(e=> ({
          from: e.from,
          to: e.to,
          value: 1 / (e.weight + 0.1),
          title: `Distance: ${e.weight.toFixed(3)}`
        }))

        networkRef.current.setData({nodes, edges})
        console.log('Graph data loaded successfully')
        setLoading(false)
      })
      .catch(err => {
        console.error('Error fetching graph:', err)
        setError(err.message)
        setLoading(false)
      })
  }, [metric])

  if (error) {
    return (
      <div className="graph-error" style={{
        padding: '20px',
        color: 'red',
        border: '1px solid red',
        margin: '20px'
      }}>
        <h3>Error loading graph</h3>
        <p>{error}</p>
        <button onClick={() => window.location.reload()}>Reload Page</button>
      </div>
    )
  }

  return (
    <div style={{position: 'relative', width: '100%', height: '100%'}}>
      {loading && (
        <div style={{
          position: 'absolute',
          top: '50%',
          left: '50%',
          transform: 'translate(-50%, -50%)',
          fontSize: '18px',
          color: '#666'
        }}>
          Loading graph...
        </div>
      )}
      <div
        className="graph"
        ref={ref}
        style={{
          width: '100%',
          height: '100%',
          border: '1px solid #ddd',
          background: '#fafafa'
        }}
      />
    </div>
  )
}
