import React, { useEffect, useRef, useState } from 'react'
import ForceGraph3D from 'react-force-graph-3d'
import * as THREE from 'three'

const API = 'http://localhost:8000'

// Scale factor to make 3D effect more pronounced
const SCALE_FACTOR = 150

export default function Graph3D({metric, onSelect}){
  const [graphData, setGraphData] = useState({nodes: [], links: []})
  const fgRef = useRef()

  // Generate unique color for each node
  const getUniqueColor = (index, total) => {
    // Use HSL color space for evenly distributed colors
    const hue = (index * 360 / total) % 360
    const saturation = 70 + (index % 3) * 10 // 70-90% saturation
    const lightness = 50 + (index % 2) * 10 // 50-60% lightness
    return `hsl(${hue}, ${saturation}%, ${lightness}%)`
  }

  useEffect(()=>{
    fetch(`${API}/graph3d?metric=${metric}`)
      .then(r=>r.json())
      .then(g=>{
        // Transform data for react-force-graph-3d format with enhanced scaling
        const nodes = g.nodes.map((n, idx) => ({
          id: n.id,
          name: n.label,
          group: n.group,
          community: n.community,
          color: getUniqueColor(idx, g.nodes.length),
          x: n.x * SCALE_FACTOR,
          y: n.y * SCALE_FACTOR,
          z: n.z * SCALE_FACTOR
        }))
        const links = g.edges.map(e=> ({
          source: e.from,
          target: e.to,
          value: e.weight
        }))
        setGraphData({nodes, links})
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
  }

  return (
    <div className="graph-3d" style={{width: '100%', height: '100%'}}>
      <ForceGraph3D
        ref={fgRef}
        graphData={graphData}
        nodeLabel="name"
        nodeColor={node => node.color}
        nodeOpacity={0.9}
        nodeRelSize={6}
        linkWidth={link => (1.5 - link.value) * 2}
        linkOpacity={0.5}
        linkDirectionalParticles={0}
        onNodeClick={handleNodeClick}
        enableNodeDrag={true}
        enableNavigationControls={true}
        showNavInfo={true}
        backgroundColor="#f5f5f5"
        d3AlphaDecay={0.01}
        d3VelocityDecay={0.3}
      />
    </div>
  )
}
