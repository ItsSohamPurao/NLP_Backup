import React, { useEffect, useRef, useState } from 'react'
import ForceGraph3D from 'react-force-graph-3d'
import * as THREE from 'three'

const API = 'http://localhost:8000'

// Scale factor to make 3D effect more pronounced
const SCALE_FACTOR = 150

export default function Graph3D({metric, onSelect}){
  const [graphData, setGraphData] = useState({nodes: [], links: []})
  const [selectedNode, setSelectedNode] = useState(null)
  const [highlightNodes, setHighlightNodes] = useState(new Set())
  const [highlightLinks, setHighlightLinks] = useState(new Set())
  const fgRef = useRef()
  const originalColorsRef = useRef({})

  // All nodes are blue for visibility
  const getNodeColor = () => {
    return '#0066ff'  // Bright blue color for all nodes
  }

  useEffect(()=>{
    fetch(`${API}/graph3d?metric=${metric}`)
      .then(r=>r.json())
      .then(g=>{
        // Transform data for react-force-graph-3d format with enhanced scaling
        const nodes = g.nodes.map((n) => {
          if (n.virtual) {
            // Virtual nodes (categories) - lighter blue
            const color = '#6699ff'
            originalColorsRef.current[n.id] = color
            return {
              id: n.id,
              name: n.label,
              group: n.group,
              virtual: true,
              color: color
            }
          }
          // Regular concept nodes - all blue
          const color = getNodeColor()
          originalColorsRef.current[n.id] = color
          return {
            id: n.id,
            name: n.label,
            group: n.group,
            community: n.community,
            topic: n.topic,
            virtual: false,
            color: color,
            x: n.x * SCALE_FACTOR,
            y: n.y * SCALE_FACTOR,
            z: n.z * SCALE_FACTOR
          }
        })
        const links = g.edges.map(e=> ({
          source: e.from,
          target: e.to,
          value: e.weight,
          type: e.type || 'semantic'
        }))
        setGraphData({nodes, links})

        // Reset selection when data changes
        setSelectedNode(null)
        setHighlightNodes(new Set())
        setHighlightLinks(new Set())
      })
      .catch(err => {
        console.error('Error fetching 3D graph:', err)
      })
  }, [metric])

  useEffect(() => {
    // Add grid helpers and background plane after graph is initialized
    if (fgRef.current && graphData.nodes.length > 0) {
      const scene = fgRef.current.scene()

      // Remove old grids if they exist
      const oldGrids = scene.children.filter(child => child.name && child.name.startsWith('grid-'))
      oldGrids.forEach(grid => scene.remove(grid))

      // Create semi-transparent grid on XY plane (back wall)
      const gridSize = SCALE_FACTOR * 5
      const divisions = 20
      const gridHelperXY = new THREE.GridHelper(gridSize, divisions, 0x888888, 0xcccccc)
      gridHelperXY.rotation.x = Math.PI / 2
      gridHelperXY.position.z = -gridSize / 3
      gridHelperXY.material.opacity = 0.2
      gridHelperXY.material.transparent = true
      gridHelperXY.name = 'grid-xy'
      scene.add(gridHelperXY)

      // Create semi-transparent grid on XZ plane (floor)
      const gridHelperXZ = new THREE.GridHelper(gridSize, divisions, 0x888888, 0xcccccc)
      gridHelperXZ.position.y = -gridSize / 3
      gridHelperXZ.material.opacity = 0.15
      gridHelperXZ.material.transparent = true
      gridHelperXZ.name = 'grid-xz'
      scene.add(gridHelperXZ)

      // Create semi-transparent grid on YZ plane (side wall)
      const gridHelperYZ = new THREE.GridHelper(gridSize, divisions, 0x888888, 0xcccccc)
      gridHelperYZ.rotation.z = Math.PI / 2
      gridHelperYZ.position.x = -gridSize / 3
      gridHelperYZ.material.opacity = 0.15
      gridHelperYZ.material.transparent = true
      gridHelperYZ.name = 'grid-yz'
      scene.add(gridHelperYZ)

      // Add ambient lighting for better depth perception
      const ambientLight = new THREE.AmbientLight(0xffffff, 0.8)
      ambientLight.name = 'grid-ambient-light'
      scene.add(ambientLight)

      // Add directional light for shadows
      const dirLight = new THREE.DirectionalLight(0xffffff, 0.5)
      dirLight.position.set(1, 1, 1)
      dirLight.name = 'grid-directional-light'
      scene.add(dirLight)
    }
  }, [graphData])

  const handleNodeClick = (node) => {
    if(onSelect && node){
      onSelect(node.id)
    }

    // Update selection and highlighting
    if (node) {
      setSelectedNode(node.id)

      // Find neighbors
      const neighbors = new Set()
      const connectedLinks = new Set()

      graphData.links.forEach(link => {
        if (link.source.id === node.id || link.source === node.id) {
          const targetId = link.target.id || link.target
          neighbors.add(targetId)
          connectedLinks.add(link)
        }
        if (link.target.id === node.id || link.target === node.id) {
          const sourceId = link.source.id || link.source
          neighbors.add(sourceId)
          connectedLinks.add(link)
        }
      })

      setHighlightNodes(neighbors)
      setHighlightLinks(connectedLinks)
    }
  }

  const handleBackgroundClick = () => {
    setSelectedNode(null)
    setHighlightNodes(new Set())
    setHighlightLinks(new Set())
  }

  return (
    <div className="graph-3d" style={{width: '100%', height: '100%'}}>
      <ForceGraph3D
        ref={fgRef}
        graphData={graphData}
        nodeLabel="name"
        nodeColor={() => {
          // All nodes are blue
          return '#0066ff'
        }}
        nodeOpacity={node => {
          if (node.virtual) return 0.8
          if (selectedNode === node.id) return 1
          if (highlightNodes.has(node.id)) return 1
          if (selectedNode) return 0.4
          return 1
        }}
        nodeRelSize={node => {
          if (node.virtual) return 40
          if (selectedNode === node.id) return 35
          if (highlightNodes.has(node.id)) return 32
          return 30
        }}
        linkLabel={link => link.type === 'hierarchical' ? 'Hierarchical' : `Dist: ${link.value.toFixed(3)}`}
        linkWidth={link => {
          if (highlightLinks.has(link)) return 3
          if (link.type === 'hierarchical') return 1
          return (1.5 - link.value) * 2
        }}
        linkOpacity={link => {
          if (highlightLinks.has(link)) return 0.8
          if (selectedNode) return 0.15
          if (link.type === 'hierarchical') return 0.3
          return 0.5
        }}
        linkColor={link => {
          if (highlightLinks.has(link)) return '#ff0000'
          if (link.type === 'hierarchical') return '#999999'
          return '#848484'
        }}
        linkDirectionalParticles={0}
        onNodeClick={handleNodeClick}
        onBackgroundClick={handleBackgroundClick}
        enableNodeDrag={true}
        enableNavigationControls={true}
        showNavInfo={true}
        backgroundColor="#ffffff"
        d3AlphaDecay={0.01}
        d3VelocityDecay={0.3}
        warmupTicks={100}
        cooldownTicks={0}
      />
    </div>
  )
}
