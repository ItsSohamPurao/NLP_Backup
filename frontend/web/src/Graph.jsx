import React, { useEffect, useRef, useState } from 'react'
import { Network } from 'vis-network/standalone'

const API = 'http://localhost:8000'

// Generate unique vibrant color for each node
const getNodeColor = (index, total) => {
  // Use HSL color space for evenly distributed vibrant colors
  const hue = (index * 360 / total) % 360
  const saturation = 75 + (index % 3) * 8  // 75-91% saturation for vibrant colors
  const lightness = 45 + (index % 3) * 5   // 45-55% lightness (visible, vibrant colors)
  return `hsl(${hue}, ${saturation}%, ${lightness}%)`
}

export default function Graph({metric, onSelect}){
  const ref = useRef(null)
  const networkRef = useRef(null)
  const [error, setError] = useState(null)
  const [loading, setLoading] = useState(true)
  const [selectedNode, setSelectedNode] = useState(null)
  const [graphData, setGraphData] = useState({nodes: [], edges: []})
  const originalColorsRef = useRef({})

  // Helper function to find neighbors of a node
  const getNeighbors = (nodeId) => {
    const neighbors = new Set()
    graphData.edges.forEach(edge => {
      if (edge.from === nodeId) neighbors.add(edge.to)
      if (edge.to === nodeId) neighbors.add(edge.from)
    })
    return neighbors
  }

  // Highlight neighbors in red
  const highlightNeighbors = (nodeId) => {
    if (!networkRef.current) return

    const neighbors = getNeighbors(nodeId)
    const allNodes = networkRef.current.body.data.nodes.get()
    const updates = []

    allNodes.forEach(node => {
      if (!originalColorsRef.current[node.id]) {
        originalColorsRef.current[node.id] = node.color
      }

      if (node.id === nodeId) {
        // Selected node - keep original color but make border thicker
        updates.push({
          id: node.id,
          color: {
            ...originalColorsRef.current[node.id],
            border: '#000000'
          },
          borderWidth: 6
        })
      } else if (neighbors.has(node.id)) {
        // Neighbor nodes - make them red
        updates.push({
          id: node.id,
          color: {
            background: '#ff0000',
            border: '#cc0000',
            highlight: {
              background: '#ff3333',
              border: '#000000'
            }
          }
        })
      } else {
        // Other nodes - dim them
        const originalColor = originalColorsRef.current[node.id]
        updates.push({
          id: node.id,
          color: originalColor,
          opacity: 0.3
        })
      }
    })

    networkRef.current.body.data.nodes.update(updates)

    // Highlight edges connected to selected node
    const allEdges = networkRef.current.body.data.edges.get()
    const edgeUpdates = allEdges.map(edge => {
      if (edge.from === nodeId || edge.to === nodeId) {
        return {
          id: edge.id,
          color: {
            color: '#ff0000',
            highlight: '#ff0000'
          },
          width: 3
        }
      } else {
        return {
          id: edge.id,
          color: {
            color: '#cccccc',
            highlight: '#cccccc'
          },
          width: 1
        }
      }
    })
    networkRef.current.body.data.edges.update(edgeUpdates)
  }

  // Reset all colors to original
  const resetColors = () => {
    if (!networkRef.current) return

    const allNodes = networkRef.current.body.data.nodes.get()
    const updates = allNodes.map(node => ({
      id: node.id,
      color: originalColorsRef.current[node.id] || node.color,
      borderWidth: 3,
      opacity: 1
    }))
    networkRef.current.body.data.nodes.update(updates)

    // Reset edge colors
    const allEdges = networkRef.current.body.data.edges.get()
    const edgeUpdates = allEdges.map(edge => ({
      id: edge.id,
      color: edge.dashes ? '#999' : '#848484',
      width: undefined
    }))
    networkRef.current.body.data.edges.update(edgeUpdates)

    originalColorsRef.current = {}
  }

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
          size: 30,
          font: {size: 16, color: '#333', bold: true},
          borderWidth: 3,
          shadow: true,
          chosen: {
            node: function(values, id, selected, hovering) {
              values.borderWidth = 4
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
          const clickedNodeId = params.nodes[0]
          setSelectedNode(clickedNodeId)
          onSelect(clickedNodeId)

          // Highlight neighbors in red
          highlightNeighbors(clickedNodeId)
        } else {
          // Clicked on empty space - reset colors
          setSelectedNode(null)
          resetColors()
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
          // Virtual nodes (categories) have different styling
          if (n.virtual) {
            return {
              id: n.id,
              label: n.label,
              group: n.group,
              title: n.label,
              shape: 'box',
              color: {
                background: '#555555',
                border: '#333333',
                highlight: {
                  background: '#666666',
                  border: '#000000'
                }
              },
              font: {
                size: 14,
                color: '#ffffff',
                bold: true
              }
            }
          }

          // Regular concept nodes - unique vibrant color per node
          const color = getNodeColor(idx, g.nodes.length)
          return {
            id: n.id,
            label: n.label,
            group: n.group,
            topic: n.topic,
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
          value: e.type === 'hierarchical' ? 1 : 1 / (e.weight + 0.1),
          title: e.type === 'hierarchical' ? 'Hierarchical relationship' : `Distance: ${e.weight.toFixed(3)}`,
          dashes: e.type === 'hierarchical',  // Dotted line for hierarchical edges
          color: e.type === 'hierarchical' ? '#999' : '#848484'
        }))

        // Store graph data for neighbor lookups
        setGraphData({nodes, edges})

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
