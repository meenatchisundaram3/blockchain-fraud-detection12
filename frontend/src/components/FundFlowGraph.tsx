import React, { useState } from 'react';
import { 
  Activity, ZoomIn, ZoomOut, RotateCcw, Wallet, Landmark, Shuffle, Cpu
} from 'lucide-react';
import { motion } from 'framer-motion';

export interface GraphNode {
  id: string;
  label: string;
  full_address?: string;
  type: 'target' | 'mixer' | 'exchange' | 'dex' | 'wallet' | 'contract';
  balance?: string;
  network?: string;
  risk: 'safe' | 'caution' | 'danger';
}

export interface GraphEdge {
  source: string;
  target: string;
  label: string;
  volume: string;
  direction: 'inflow' | 'outflow' | 'interaction';
}

export interface FundFlowGraphProps {
  nodes?: GraphNode[];
  edges?: GraphEdge[];
  targetAddress: string;
}

const FundFlowGraph: React.FC<FundFlowGraphProps> = ({ nodes = [], edges = [], targetAddress }) => {
  const [selectedNode, setSelectedNode] = useState<GraphNode | null>(null);
  const [zoom, setZoom] = useState(1);

  // Preset node positions arranged radially around the center target
  const nodePositions: Record<string, { x: number; y: number }> = {
    target: { x: 380, y: 220 },
    funding: { x: 120, y: 120 },
    dex_router: { x: 640, y: 130 },
    counterparty_1: { x: 670, y: 320 },
    vault_contract: { x: 160, y: 320 },
  };

  const getNodeIcon = (type: GraphNode['type']) => {
    switch (type) {
      case 'target': return Wallet;
      case 'mixer': return Shuffle;
      case 'exchange': return Landmark;
      case 'dex': return Activity;
      case 'contract': return Cpu;
      default: return Wallet;
    }
  };

  const getNodeColor = (node: GraphNode) => {
    if (node.type === 'target') return { bg: 'bg-cyber-purple/20', border: 'border-cyber-purple', glow: 'shadow-cyber-glow-purple', text: 'text-cyber-purple' };
    if (node.risk === 'danger') return { bg: 'bg-rose-500/20', border: 'border-rose-500', glow: 'shadow-[0_0_15px_rgba(239,68,68,0.3)]', text: 'text-rose-400' };
    if (node.risk === 'caution') return { bg: 'bg-amber-500/20', border: 'border-amber-500', glow: 'shadow-[0_0_15px_rgba(245,158,11,0.3)]', text: 'text-amber-400' };
    return { bg: 'bg-emerald-500/20', border: 'border-emerald-500', glow: 'shadow-[0_0_15px_rgba(16,185,129,0.3)]', text: 'text-emerald-400' };
  };

  return (
    <div className="flex flex-col gap-4">
      {/* Visual Canvas Container */}
      <div className="relative w-full h-[450px] bg-cyber-bg/95 border border-cyber-border rounded-2xl overflow-hidden shadow-2xl">
        
        {/* Background Grid & Radar Circle */}
        <div className="absolute inset-0 bg-[radial-gradient(#1e293b_1px,transparent_1px)] [background-size:20px_20px] opacity-40 pointer-events-none" />
        <div className="absolute top-1/2 left-1/2 -translate-x-1/2 -translate-y-1/2 w-80 h-80 rounded-full border border-cyber-border/40 pointer-events-none animate-pulse" />
        <div className="absolute top-1/2 left-1/2 -translate-x-1/2 -translate-y-1/2 w-[480px] h-[480px] rounded-full border border-cyber-border/20 pointer-events-none" />

        {/* Zoom Controls */}
        <div className="absolute top-4 right-4 z-20 flex items-center gap-1.5 bg-cyber-card/90 border border-cyber-border rounded-lg p-1">
          <button
            onClick={() => setZoom((z: number) => Math.min(z + 0.15, 1.4))}
            className="p-1.5 hover:bg-cyber-card-light rounded text-slate-300 hover:text-white cursor-pointer"
            title="Zoom In"
          >
            <ZoomIn className="h-4 w-4" />
          </button>
          <button
            onClick={() => setZoom((z: number) => Math.max(z - 0.15, 0.7))}
            className="p-1.5 hover:bg-cyber-card-light rounded text-slate-300 hover:text-white cursor-pointer"
            title="Zoom Out"
          >
            <ZoomOut className="h-4 w-4" />
          </button>
          <button
            onClick={() => { setZoom(1); setSelectedNode(null); }}
            className="p-1.5 hover:bg-cyber-card-light rounded text-slate-300 hover:text-white cursor-pointer"
            title="Reset View"
          >
            <RotateCcw className="h-3.5 w-3.5" />
          </button>
        </div>

        {/* Legend */}
        <div className="absolute bottom-4 left-4 z-20 flex flex-wrap gap-3 bg-cyber-card/90 border border-cyber-border/80 rounded-xl px-3.5 py-2 text-[11px] font-mono">
          <div className="flex items-center gap-1.5">
            <span className="h-2.5 w-2.5 rounded-full bg-cyber-purple" />
            <span className="text-slate-300">Audited Target</span>
          </div>
          <div className="flex items-center gap-1.5">
            <span className="h-2.5 w-2.5 rounded-full bg-emerald-400" />
            <span className="text-slate-300">Clean / DEX</span>
          </div>
          <div className="flex items-center gap-1.5">
            <span className="h-2.5 w-2.5 rounded-full bg-rose-500" />
            <span className="text-slate-300">Mixer / High Risk</span>
          </div>
        </div>

        {/* SVG Graph Canvas */}
        <svg 
          className="w-full h-full cursor-grab active:cursor-grabbing select-none"
          viewBox="0 0 800 450"
          style={{ transform: `scale(${zoom})`, transformOrigin: 'center center', transition: 'transform 0.2s ease-out' }}
        >
          <defs>
            <marker
              id="arrow-inflow"
              viewBox="0 0 10 10"
              refX="22"
              refY="5"
              markerWidth="6"
              markerHeight="6"
              orient="auto-start-reverse"
            >
              <path d="M 0 0 L 10 5 L 0 10 z" fill="#10b981" />
            </marker>
            <marker
              id="arrow-outflow"
              viewBox="0 0 10 10"
              refX="22"
              refY="5"
              markerWidth="6"
              markerHeight="6"
              orient="auto-start-reverse"
            >
              <path d="M 0 0 L 10 5 L 0 10 z" fill="#06b6d4" />
            </marker>
            <marker
              id="arrow-danger"
              viewBox="0 0 10 10"
              refX="22"
              refY="5"
              markerWidth="6"
              markerHeight="6"
              orient="auto-start-reverse"
            >
              <path d="M 0 0 L 10 5 L 0 10 z" fill="#ef4444" />
            </marker>
          </defs>

          {/* Edges / Transaction Paths */}
          {edges.map((edge, index) => {
            const start = nodePositions[edge.source] || { x: 200, y: 200 };
            const end = nodePositions[edge.target] || { x: 400, y: 200 };
            const midX = (start.x + end.x) / 2;
            const midY = (start.y + end.y) / 2;
            const isDanger = edge.source === 'funding' && nodes.find(n => n.id === 'funding')?.risk === 'danger';

            return (
              <g key={`edge-${index}`} className="group">
                {/* Curved Connection Path */}
                <path
                  d={`M ${start.x} ${start.y} Q ${midX} ${midY - 15} ${end.x} ${end.y}`}
                  fill="none"
                  stroke={isDanger ? '#ef4444' : edge.direction === 'inflow' ? '#10b981' : '#06b6d4'}
                  strokeWidth="2"
                  strokeDasharray="5,5"
                  className="opacity-70 group-hover:opacity-100 transition-opacity"
                  markerEnd={isDanger ? 'url(#arrow-danger)' : edge.direction === 'inflow' ? 'url(#arrow-inflow)' : 'url(#arrow-outflow)'}
                />

                {/* Animated Flow Particle */}
                <circle r="3" fill={isDanger ? '#ef4444' : '#06b6d4'}>
                  <animateMotion
                    path={`M ${start.x} ${start.y} Q ${midX} ${midY - 15} ${end.x} ${end.y}`}
                    dur="3s"
                    repeatCount="indefinite"
                  />
                </circle>

                {/* Edge Volume Label Pill */}
                <g transform={`translate(${midX}, ${midY - 12})`}>
                  <rect
                    x="-45"
                    y="-10"
                    width="90"
                    height="20"
                    rx="6"
                    fill="#121520"
                    stroke="#1e293b"
                    strokeWidth="1"
                    className="shadow-md"
                  />
                  <text
                    x="0"
                    y="4"
                    textAnchor="middle"
                    fill="#94a3b8"
                    fontSize="9"
                    fontFamily="monospace"
                    fontWeight="bold"
                  >
                    {edge.volume}
                  </text>
                </g>
              </g>
            );
          })}

          {/* Nodes */}
          {nodes.map((node) => {
            const pos = nodePositions[node.id] || { x: 400, y: 220 };
            const colors = getNodeColor(node);
            const isSelected = selectedNode?.id === node.id;
            const Icon = getNodeIcon(node.type);

            return (
              <g
                key={node.id}
                transform={`translate(${pos.x}, ${pos.y})`}
                onClick={() => setSelectedNode(node)}
                className="cursor-pointer group"
              >
                {/* Pulse ring for target or danger */}
                {(node.type === 'target' || node.risk === 'danger') && (
                  <circle
                    r="34"
                    fill="none"
                    stroke={node.risk === 'danger' ? '#ef4444' : '#a855f7'}
                    strokeWidth="1.5"
                    className="animate-ping opacity-25"
                  />
                )}

                {/* Node Outer Circle */}
                <circle
                  r="26"
                  fill="#121520"
                  stroke={isSelected ? '#ffffff' : (node.risk === 'danger' ? '#ef4444' : (node.type === 'target' ? '#a855f7' : '#10b981'))}
                  strokeWidth={isSelected ? '3' : '2'}
                  className="transition-all duration-300 shadow-xl"
                />

                {/* Inner Glow Fill */}
                <circle
                  r="20"
                  className={colors.bg}
                />

                {/* Node Type Text Icon / Glyphs */}
                <foreignObject x="-10" y="-10" width="20" height="20">
                  <div className={`w-full h-full flex items-center justify-center ${colors.text}`}>
                    <Icon className="h-4 w-4" />
                  </div>
                </foreignObject>

                {/* Node Label Below */}
                <text
                  x="0"
                  y="40"
                  textAnchor="middle"
                  fill={isSelected ? '#ffffff' : '#cbd5e1'}
                  fontSize="11"
                  fontFamily="sans-serif"
                  fontWeight="bold"
                  className="drop-shadow-md select-none"
                >
                  {node.label}
                </text>

                {node.balance && (
                  <text
                    x="0"
                    y="53"
                    textAnchor="middle"
                    fill="#06b6d4"
                    fontSize="9"
                    fontFamily="monospace"
                  >
                    {node.balance}
                  </text>
                )}
              </g>
            );
          })}
        </svg>
      </div>

      {/* Node Inspector Drawer */}
      {selectedNode && (
        <motion.div
          initial={{ opacity: 0, y: 10 }}
          animate={{ opacity: 1, y: 0 }}
          className="glass-panel p-4 rounded-xl border border-cyber-border flex flex-col sm:flex-row justify-between items-start sm:items-center gap-4 text-xs font-mono"
        >
          <div>
            <div className="flex items-center gap-2">
              <span className="font-bold text-white text-sm">{selectedNode.label}</span>
              <span className={`px-2 py-0.5 rounded text-[10px] uppercase font-extrabold ${
                selectedNode.risk === 'danger' ? 'bg-rose-500/20 text-rose-400 border border-rose-500/40' : 'bg-emerald-500/20 text-emerald-400 border border-emerald-500/40'
              }`}>
                {selectedNode.risk.toUpperCase()}
              </span>
            </div>
            <p className="text-slate-400 mt-1">
              Address: <span className="text-slate-200">{selectedNode.full_address || targetAddress}</span>
            </p>
          </div>

          <div className="flex items-center gap-3 shrink-0">
            {selectedNode.balance && (
              <span className="px-3 py-1.5 bg-cyber-card-light rounded-lg text-slate-200 border border-cyber-border">
                Balance: <strong className="text-cyber-cyan">{selectedNode.balance}</strong>
              </span>
            )}
            <button
              onClick={() => setSelectedNode(null)}
              className="text-slate-400 hover:text-white cursor-pointer px-2 py-1"
            >
              Dismiss
            </button>
          </div>
        </motion.div>
      )}
    </div>
  );
};

export default FundFlowGraph;
