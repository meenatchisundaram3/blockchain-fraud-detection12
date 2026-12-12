# -*- coding: utf-8 -*-
"""
Generates a crisp, professional, high-resolution Block Diagram
for AEGIS AI: AI-Based Blockchain Fraud and Rug Pull Detection Platform.
Outputs: docs/diagrams/AEGIS_AI_Project_Block_Diagram.png
"""

import os
import matplotlib.pyplot as plt
import matplotlib.patches as patches

OUTPUT_DIR = os.path.dirname(os.path.abspath(__file__))
OUTPUT_PNG = os.path.join(OUTPUT_DIR, "AEGIS_AI_Project_Block_Diagram.png")

# Set up figure
fig, ax = plt.subplots(figsize=(16, 11), dpi=300)
ax.set_xlim(0, 16)
ax.set_ylim(0, 11)
ax.axis('off')

# Color Palette (Modern Executive Tech)
c_bg = "#F8FAFC"
c_layer_bg = "#FFFFFF"
c_title = "#0F172A"
c_text_dark = "#1E293B"
c_text_muted = "#475569"

c_l1_border = "#3B82F6" # Blue (Data)
c_l1_header = "#EFF6FF"
c_l2_border = "#6366F1" # Indigo (Features)
c_l2_header = "#EEF2FF"
c_l3_border = "#8B5CF6" # Violet (AI Model)
c_l3_header = "#F5F3FF"
c_l4_border = "#EC4899" # Pink (XAI & Graph)
c_l4_header = "#FDF2F8"
c_l5_border = "#10B981" # Emerald (Output UI)
c_l5_header = "#ECFDF5"

# Draw Canvas Background
fig.patch.set_facecolor(c_bg)

# Main Title & Subtitle Header Box
header_box = patches.FancyBboxPatch((0.8, 10.05), 14.4, 0.75, boxstyle="round,pad=0.08,rounding_size=0.15",
                                    facecolor="#0F172A", edgecolor="none")
ax.add_patch(header_box)
ax.text(8.0, 10.52, "AEGIS AI: BLOCKCHAIN FRAUD & RUG PULL DETECTION SYSTEM",
        ha='center', va='center', fontsize=14, fontweight='bold', color="#FFFFFF")
ax.text(8.0, 10.22, "System Architecture & Block Diagram (Multi-Chain Data Ingestion -> AI Classification -> Graph Forensics -> Audit Dossier)",
        ha='center', va='center', fontsize=9.5, color="#94A3B8")

def draw_layer_block(x, y, w, h, border_color, header_bg, title, subtitle):
    # Main Card
    card = patches.FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.05,rounding_size=0.12",
                                  facecolor=c_layer_bg, edgecolor=border_color, linewidth=1.8)
    ax.add_patch(card)
    # Header Banner
    h_height = 0.55
    banner = patches.FancyBboxPatch((x, y + h - h_height), w, h_height, boxstyle="round,pad=0.05,rounding_size=0.12",
                                    facecolor=header_bg, edgecolor=border_color, linewidth=1.2)
    ax.add_patch(banner)
    ax.text(x + 0.25, y + h - 0.22, title, ha='left', va='center', fontsize=10.5, fontweight='bold', color=border_color)
    ax.text(x + w - 0.25, y + h - 0.22, subtitle, ha='right', va='center', fontsize=8, fontstyle='italic', color=c_text_muted)

def draw_sub_box(x, y, w, h, title, items, fill_color="#F8FAFC", edge_color="#CBD5E1"):
    box = patches.FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.04,rounding_size=0.08",
                                 facecolor=fill_color, edgecolor=edge_color, linewidth=1)
    ax.add_patch(box)
    ax.text(x + w/2, y + h - 0.22, title, ha='center', va='center', fontsize=9, fontweight='bold', color="#0F172A")
    # Horizontal line
    ax.plot([x + 0.15, x + w - 0.15], [y + h - 0.38, y + h - 0.38], color=edge_color, linewidth=0.8)
    # Bullets
    start_y = y + h - 0.58
    for i, item in enumerate(items):
        ax.text(x + 0.18, start_y - (i * 0.23), f"• {item}", ha='left', va='center', fontsize=7.6, color=c_text_dark)

# ==================== LAYER 1: DATA INGESTION ====================
draw_layer_block(0.8, 8.2, 14.4, 1.6, c_l1_border, c_l1_header,
                 "LAYER 1: MULTI-CHAIN DATA INGESTION & NODE RPC LAYER",
                 "Ethereum | BNB Chain | Polygon POS")

draw_sub_box(1.0, 8.35, 3.2, 1.25, "Bytecode Extractor",
             ["RPC JSON Disassembly", "EVM Opcodes (JUMP, CALL)", "Selfdestruct / Delegatecall"],
             fill_color="#F0F9FF", edge_color="#BAE6FD")

draw_sub_box(4.4, 8.35, 3.2, 1.25, "DEX Liquidity Collector",
             ["Uniswap v2 / v3 Pools", "PancakeSwap Reserves", "Liquidity Lock Duration"],
             fill_color="#F0F9FF", edge_color="#BAE6FD")

draw_sub_box(7.8, 8.35, 3.2, 1.25, "On-Chain Transaction Logs",
             ["Token Holder Balances", "Deployer Wallet Activity", "Transfer Fee Tracking"],
             fill_color="#F0F9FF", edge_color="#BAE6FD")

draw_sub_box(11.2, 8.35, 3.8, 1.25, "State Fork EVM Sandbox",
             ["Simulated Buy / Sell Orders", "Honeypot Trap Validation", "Slippage & 99% Tax Check"],
             fill_color="#EFF6FF", edge_color="#93C5FD")

# Arrow Down Layer 1 -> Layer 2
ax.annotate('', xy=(8.0, 7.85), xytext=(8.0, 8.2),
            arrowprops=dict(facecolor=c_l1_border, edgecolor="none", width=2.5, headwidth=8, headlength=7))

# ==================== LAYER 2: FEATURE ENGINEERING ====================
draw_layer_block(0.8, 6.2, 14.4, 1.6, c_l2_border, c_l2_header,
                 "LAYER 2: EMPIRICAL 13-DIMENSIONAL FEATURE ENGINEERING PIPELINE",
                 "Multi-Modal Normalization & Vectorization")

draw_sub_box(1.0, 6.35, 3.2, 1.25, "Bytecode Structure (4)",
             ["Proxy Pattern Presence", "Hidden Minting Functions", "Arbitrary Balance Drain", "Unverified Code Signature"],
             fill_color="#EEF2FF", edge_color="#C7D2FE")

draw_sub_box(4.4, 6.35, 3.2, 1.25, "AMM Pool Dynamics (3)",
             ["Pool Total Reserve Ratio", "Liquidity Removal Risk", "Initial Deposit Velocity"],
             fill_color="#EEF2FF", edge_color="#C7D2FE")

draw_sub_box(7.8, 6.35, 3.2, 1.25, "Ownership Entropy (3)",
             ["Top 10 Holder Concentration", "Creator Retained Supply", "Gini Inequality Index"],
             fill_color="#EEF2FF", edge_color="#C7D2FE")

draw_sub_box(11.2, 6.35, 3.8, 1.25, "Dynamic Execution (3)",
             ["Simulated Sell Gas Failure", "Extreme Tax Discrepancy", "Blacklist Transfer Restriction"],
             fill_color="#EEF2FF", edge_color="#C7D2FE")

# Arrow Down Layer 2 -> Layer 3
ax.annotate('', xy=(8.0, 5.85), xytext=(8.0, 6.2),
            arrowprops=dict(facecolor=c_l2_border, edgecolor="none", width=2.5, headwidth=8, headlength=7))

# ==================== LAYER 3: MACHINE LEARNING ENSEMBLE ====================
draw_layer_block(0.8, 4.2, 14.4, 1.6, c_l3_border, c_l3_header,
                 "LAYER 3: ARTIFICIAL INTELLIGENCE & MACHINE LEARNING INFERENCE ENGINE",
                 "Benchmark Performance: 96.45% F1-Score | 0.982 ROC-AUC")

draw_sub_box(1.0, 4.35, 3.2, 1.25, "Random Forest (Champion)",
             ["100 Estimators, Depth=12", "F1-Score: 96.45%", "Accuracy: 96.45%"],
             fill_color="#FAF5FF", edge_color="#E9D5FF")

draw_sub_box(4.4, 4.35, 3.2, 1.25, "XGBoost Classifier",
             ["Gradient Boosted Trees", "F1-Score: 95.80%", "Fast Sub-50ms Inference"],
             fill_color="#FAF5FF", edge_color="#E9D5FF")

draw_sub_box(7.8, 4.35, 3.2, 1.25, "MLP Neural Network",
             ["Multi-Layer Perceptron", "F1-Score: 94.10%", "Deep Non-Linear Patterning"],
             fill_color="#FAF5FF", edge_color="#E9D5FF")

draw_sub_box(11.2, 4.35, 3.8, 1.25, "Soft-Voting Consensus",
             ["Ensemble Probability Fusion", "Calibrated Scam Score (0 to 1)", "Confidence Thresholding"],
             fill_color="#F5F3FF", edge_color="#D8B4FE")

# Arrow Down Layer 3 -> Layer 4
ax.annotate('', xy=(8.0, 3.85), xytext=(8.0, 4.2),
            arrowprops=dict(facecolor=c_l3_border, edgecolor="none", width=2.5, headwidth=8, headlength=7))

# ==================== LAYER 4: XAI & GRAPH FORENSICS ====================
draw_layer_block(0.8, 2.2, 14.4, 1.6, c_l4_border, c_l4_header,
                 "LAYER 4: EXPLAINABLE AI (XAI) & TOPOLOGICAL GRAPH FORENSICS",
                 "Interpretability & Network Topology G=(V,E)")

draw_sub_box(1.0, 2.35, 4.4, 1.25, "TreeSHAP Attribution Engine",
             ["Decomposes composite risk score into individual feature impacts",
              "Identifies root fraud drivers (e.g. 78% Creator Concentration)",
              "Generates transparent local and global explanation plots"],
             fill_color="#FDF2F8", edge_color="#FBCFE8")

draw_sub_box(5.6, 2.35, 4.4, 1.25, "NetworkX Topological Graph Engine",
             ["Directed transfer graph G = (V, E) of deployer fund flows",
              "Cyclic wash trading & circular volume loop detection",
              "Direct heuristic matching against Tornado Cash mixer hops"],
             fill_color="#FDF2F8", edge_color="#FBCFE8")

draw_sub_box(10.2, 2.35, 4.8, 1.25, "Sanctioned Address & Exploit Registry",
             ["Curated intelligence base of historic rug pulls & exploits",
              "Known high-risk protocols (Ronin Exploiter, Fake Squid)",
              "Real-time wallet tagging and flag classification"],
             fill_color="#FDF2F8", edge_color="#FBCFE8")

# Arrow Down Layer 4 -> Layer 5
ax.annotate('', xy=(8.0, 1.85), xytext=(8.0, 2.2),
            arrowprops=dict(facecolor=c_l4_border, edgecolor="none", width=2.5, headwidth=8, headlength=7))

# ==================== LAYER 5: APPLICATION & DASHBOARD ====================
draw_layer_block(0.8, 0.25, 14.4, 1.55, c_l5_border, c_l5_header,
                 "LAYER 5: PRESENTATION & DECISION-SUPPORT APPLICATION LAYER",
                 "Turnaround: 135.7 ms | Pre-Trade Defense")

draw_sub_box(1.0, 0.35, 4.2, 1.2, "FastAPI High-Speed Backend",
             ["Asynchronous Python 3.12 Engine", "Redis In-Memory Key Caching", "Sub-150ms Turnaround Guarantee"],
             fill_color="#ECFDF5", edge_color="#A7F3D0")

draw_sub_box(5.4, 0.35, 4.6, 1.2, "React 18 & Tailwind Web Dashboard",
             ["One-Click Smart Contract / Wallet Address Auditor", "Interactive Circular SVG Risk Gauges & Radar Charts", "Verified Presets (Vitalik, Uniswap, Mixer, Exploiter)"],
             fill_color="#ECFDF5", edge_color="#A7F3D0")

draw_sub_box(10.2, 0.35, 4.8, 1.2, "Audit Dossier PDF Generator",
             ["Official Institutional Audit PDF Reports", "Cryptographic Hash & Verifiable Timestamping", "Investor Pre-Trade Warning Recommendations"],
             fill_color="#ECFDF5", edge_color="#A7F3D0")

plt.tight_layout()
plt.savefig(OUTPUT_PNG, bbox_inches='tight', dpi=300)
plt.close()
print(f"[Block Diagram Generated] -> {OUTPUT_PNG}")
