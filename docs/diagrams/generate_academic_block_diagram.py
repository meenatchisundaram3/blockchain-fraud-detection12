# -*- coding: utf-8 -*-
"""
Generates a minimalist, rigorous, human-designed Academic Block Diagram
suitable for IEEE / ACM / Elsevier Conference and Journal Publications.

Design Principles:
- Pure white background (#FFFFFF)
- Academic grayscale with subtle navy/slate accents
- Times New Roman typography
- Clear mathematical notation: x in R^13, P(Y=1|x), phi_i
- Sharp rectangular module blocks with standard dashed sub-modules
- Clean orthogonal connecting arrows with exact transmission labels
- Vector-quality output: 600 DPI PNG and Vector PDF

Outputs:
1. docs/diagrams/AEGIS_AI_Academic_Block_Diagram.png
2. docs/diagrams/AEGIS_AI_Academic_Block_Diagram.pdf
"""

import os
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.patches import FancyArrowPatch

OUTPUT_DIR = os.path.dirname(os.path.abspath(__file__))
PNG_PATH = os.path.join(OUTPUT_DIR, "AEGIS_AI_Academic_Block_Diagram.png")
PDF_PATH = os.path.join(OUTPUT_DIR, "AEGIS_AI_Academic_Block_Diagram.pdf")

# Configure Matplotlib for academic publication standard
plt.rcParams['font.family'] = 'serif'
plt.rcParams['font.serif'] = ['Times New Roman', 'DejaVu Serif', 'Liberation Serif', 'serif']
plt.rcParams['mathtext.fontset'] = 'stix'

fig, ax = plt.subplots(figsize=(15, 6.2), dpi=600)
ax.set_xlim(0, 15)
ax.set_ylim(0, 6.2)
ax.axis('off')
fig.patch.set_facecolor('#FFFFFF')

# Academic Color Palette (Minimalist, Print-Safe)
c_border = "#1E293B"      # Dark slate border
c_box_bg = "#F8FAFC"      # Very subtle off-white fill
c_sub_bg = "#FFFFFF"      # Pure white internal modules
c_header_bg = "#0F172A"   # Dark navy for title bar
c_accent = "#0284C7"      # Subtle technical blue for flow arrows
c_text_main = "#0F172A"
c_text_sub = "#334155"

def draw_module_container(x, y, w, h, title, phase_num):
    # Outer Container
    rect = patches.Rectangle((x, y), w, h, linewidth=1.4, edgecolor=c_border,
                             facecolor=c_box_bg, zorder=1)
    ax.add_patch(rect)
    
    # Title Header Bar
    bar_h = 0.42
    header_rect = patches.Rectangle((x, y + h - bar_h), w, bar_h, linewidth=1.4,
                                    edgecolor=c_border, facecolor="#E2E8F0", zorder=2)
    ax.add_patch(header_rect)
    
    ax.text(x + w/2, y + h - (bar_h/2), f"Phase {phase_num}: {title}",
            ha='center', va='center', fontsize=9.5, fontweight='bold',
            color=c_text_main, zorder=3)

def draw_inner_box(x, y, w, h, title, items, is_dashed=False):
    style = '--' if is_dashed else '-'
    box = patches.Rectangle((x, y), w, h, linewidth=0.9, linestyle=style,
                            edgecolor="#64748B", facecolor=c_sub_bg, zorder=3)
    ax.add_patch(box)
    
    # Sub-header
    ax.text(x + w/2, y + h - 0.22, title, ha='center', va='center',
            fontsize=8.5, fontweight='bold', color="#0F172A", zorder=4)
    # Divider line
    ax.plot([x + 0.1, x + w - 0.1], [y + h - 0.35, y + h - 0.35],
            color="#CBD5E1", linewidth=0.7, zorder=4)
    
    # Text items
    start_y = y + h - 0.52
    for i, item in enumerate(items):
        ax.text(x + 0.12, start_y - (i * 0.22), item, ha='left', va='center',
                fontsize=7.5, color=c_text_sub, zorder=4)

def draw_flow_arrow(x1, y1, x2, y2, label="", label_pos=(0, 0), is_bidirectional=False):
    # Arrow line
    arrow = patches.FancyArrow(x1, y1, x2 - x1, y2 - y1, width=0.02,
                               length_includes_head=True, head_width=0.12, head_length=0.14,
                               edgecolor=c_accent, facecolor=c_accent, zorder=5)
    ax.add_patch(arrow)
    if is_bidirectional:
        arrow_rev = patches.FancyArrow(x2, y2, x1 - x2, y1 - y2, width=0.02,
                                       length_includes_head=True, head_width=0.12, head_length=0.14,
                                       edgecolor=c_accent, facecolor=c_accent, zorder=5)
        ax.add_patch(arrow_rev)
    if label:
        lx = (x1 + x2)/2 + label_pos[0]
        ly = (y1 + y2)/2 + label_pos[1]
        ax.text(lx, ly, label, ha='center', va='center', fontsize=7.5,
                fontstyle='italic', fontweight='bold', color="#0369A1",
                bbox=dict(boxstyle="square,pad=0.2", facecolor="#FFFFFF", edgecolor="#BAE6FD", linewidth=0.6),
                zorder=6)

# ==================== INPUT BLOCK ====================
# Target Contract Input
inp_rect = patches.Rectangle((0.4, 2.3), 1.8, 1.6, linewidth=1.4, edgecolor="#0F172A",
                             facecolor="#F1F5F9", zorder=2)
ax.add_patch(inp_rect)
ax.text(1.3, 3.45, "INPUT", ha='center', va='center', fontsize=9.5, fontweight='bold', color="#0F172A", zorder=3)
ax.plot([0.6, 2.0], [3.25, 3.25], color="#94A3B8", linewidth=0.8, zorder=3)
ax.text(1.3, 2.95, "Target Contract\nAddress (0x...)", ha='center', va='center', fontsize=8, color="#1E293B", zorder=3)
ax.text(1.3, 2.55, "Chain: ETH / BSC", ha='center', va='center', fontsize=7.5, fontstyle='italic', color="#475569", zorder=3)

# Arrow from Input to Phase 1
draw_flow_arrow(2.2, 3.1, 2.7, 3.1, label="RPC Query", label_pos=(0, 0.28))

# ==================== PHASE 1: DATA EXTRACTION ====================
draw_module_container(2.7, 0.8, 2.7, 4.6, "Data Ingestion", "1")
draw_inner_box(2.85, 3.8, 2.4, 1.1, "Multi-Chain RPC Client",
               ["• eth_getCode (Bytecode)", "• eth_getStorageAt", "• Concurrent Node Sync"])
draw_inner_box(2.85, 2.4, 2.4, 1.25, "DEX AMM Query Engine",
               ["• Uniswap v2/v3 Reserves", "• PancakeSwap Factory", "• Liquidity Lock Records"])
draw_inner_box(2.85, 1.0, 2.4, 1.25, "EVM State Fork Sandbox",
               ["• Local Ganache/Anvil Fork", "• Simulated Buy/Sell Exec", "• Transfer Tax Trap Check"])

# Arrow Phase 1 -> Phase 2
draw_flow_arrow(5.4, 3.1, 5.9, 3.1, label="Raw Artifacts", label_pos=(0, 0.28))

# ==================== PHASE 2: FEATURE ENGINEERING ====================
draw_module_container(5.9, 0.8, 2.7, 4.6, "Feature Engineering", "2")
draw_inner_box(6.05, 3.8, 2.4, 1.1, "Static Bytecode Disassembly",
               ["• Opcode Frequencies", "• DELEGATECALL / SELFDESTRUCT", "• Hidden Mint Function Flags"])
draw_inner_box(6.05, 2.4, 2.4, 1.25, "Dynamic Liquidity Metrics",
               ["• Pool Reserve Balance Ratio", "• Creator Withdrawable Cap", "• Initial Lockup Duration"])
draw_inner_box(6.05, 1.0, 2.4, 1.25, "Ownership & Behavioral",
               ["• Top 10 Holder Concentration", "• Gini Inequality Coefficient", "• Simulated Sell Gas Penalty"])

# Arrow Phase 2 -> Phase 3
draw_flow_arrow(8.6, 3.1, 9.1, 3.1, label="Feature Vector", label_pos=(0, 0.28))

# ==================== PHASE 3: ML CLASSIFICATION ====================
draw_module_container(9.1, 0.8, 2.7, 4.6, "Inference Core", "3")
draw_inner_box(9.25, 3.8, 2.4, 1.1, "Vector Normalization",
               [r"• Min-Max Scaler: $\mathbf{x} \in \mathbb{R}^{13}$", "• Synthetic SMOTE Balancing", "• Multicollinearity Pruning"])
draw_inner_box(9.25, 2.3, 2.4, 1.35, "Ensemble Classifiers",
               ["• Random Forest (100 Trees)", "• XGBoost Gradient Booster", "• Multi-Layer Perceptron (MLP)"])
draw_inner_box(9.25, 1.0, 2.4, 1.15, "Decision Aggregator",
               [r"• Soft-Voting Consensus", r"• Score: $P(Y=1 \mid \mathbf{x})$", "• Confidence Calibration"])

# Arrow Phase 3 -> Phase 4
draw_flow_arrow(11.8, 3.1, 12.3, 3.1, label="Verdict & Score", label_pos=(0, 0.28))

# ==================== PHASE 4: AUDIT DOSSIER & VERDICT ====================
draw_module_container(12.3, 0.8, 2.3, 4.6, "Decision & XAI", "4")
draw_inner_box(12.45, 3.6, 2.0, 1.3, "Explainable AI",
               [r"• TreeSHAP Values ($\phi_i$)", "• Root Cause Decomposition", "• Risk Factor Breakdown"])
draw_inner_box(12.45, 2.2, 2.0, 1.25, "Graph Forensics",
               [r"• Directed Graph $G=(V,E)$", "• Wash Trading Cycles", "• Mixer Hop Detection"])

# Output Block inside Phase 4
verdict_box = patches.Rectangle((12.45, 0.95), 2.0, 1.1, linewidth=1.2,
                                edgecolor="#059669", facecolor="#F0FDF4", zorder=3)
ax.add_patch(verdict_box)
ax.text(13.45, 1.82, "SECURITY VERDICT", ha='center', va='center',
        fontsize=8.5, fontweight='bold', color="#065F46", zorder=4)
ax.plot([12.6, 14.3], [1.68, 1.68], color="#A7F3D0", linewidth=0.7, zorder=4)
ax.text(13.45, 1.48, r"$\hat{y} \in \{\text{Benign}, \text{Scam}\}$", ha='center', va='center',
        fontsize=8, fontweight='bold', color="#064E3B", zorder=4)
ax.text(13.45, 1.20, r"Risk Index: $S \in [0, 100]$", ha='center', va='center',
        fontsize=8, color="#047857", zorder=4)

# Top Caption (Academic Paper Style)
ax.text(7.5, 5.85, "Fig. 1. End-to-end modular system architecture of the AEGIS AI blockchain fraud detection framework.",
        ha='center', va='center', fontsize=10, fontweight='bold', color="#0F172A")
ax.text(7.5, 5.58, "Depicting four sequential phases: (1) Multi-chain RPC data ingestion, (2) 13-D empirical feature engineering, "
                   "(3) Supervised machine learning inference core, and (4) Explainable AI (TreeSHAP) audit dossier generation.",
        ha='center', va='center', fontsize=8, fontstyle='italic', color="#475569")

plt.tight_layout()
plt.savefig(PNG_PATH, bbox_inches='tight', dpi=600)
plt.savefig(PDF_PATH, bbox_inches='tight')
plt.close()

print(f"[Academic Block Diagram Generated]")
print(f"  PNG (600 DPI): {PNG_PATH}")
print(f"  PDF (Vector) : {PDF_PATH}")
