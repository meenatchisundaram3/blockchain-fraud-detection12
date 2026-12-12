import os
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.patches as patches

def generate_user_pov_architecture_image(output_png_path):
    fig, ax = plt.subplots(figsize=(16, 11.5), dpi=300)
    ax.set_xlim(0, 16)
    ax.set_ylim(0, 11.5)
    ax.axis('off')

    # Color Palette
    c_bg = '#f8fafc'
    fig.patch.set_facecolor(c_bg)
    ax.set_facecolor(c_bg)

    # Main Title Header
    ax.text(8.0, 11.05, "AEGIS AI — USER POINT-OF-VIEW SYSTEM ARCHITECTURE", 
            ha='center', va='center', fontsize=16, fontweight='bold', 
            fontfamily='DejaVu Sans', color='#0f172a')
    ax.text(8.0, 10.70, "End-to-End User Operational Workflow: From Contract Submission to Actionable Threat Prevention", 
            ha='center', va='center', fontsize=10.5, fontfamily='DejaVu Sans', color='#475569')

    def draw_box(x, y, w, h, bg, border, title, items, title_color='#0f172a', title_size=9.5, body_size=7.8, badge=None):
        rect = patches.FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.10,rounding_size=0.08",
                                      facecolor=bg, edgecolor=border, linewidth=1.6)
        ax.add_patch(rect)
        
        # Badge if present (top-right, placed cleanly outside title text)
        if badge:
            bx = x + w - 0.70
            by = y + h - 0.16
            brect = patches.FancyBboxPatch((bx - 0.45, by - 0.10), 0.90, 0.20, 
                                          boxstyle="round,pad=0.02,rounding_size=0.05",
                                          facecolor='#dc2626', edgecolor='none')
            ax.add_patch(brect)
            ax.text(bx, by, badge, ha='center', va='center', fontsize=6.5, fontweight='bold', color='#ffffff')

        # Title
        t_x = x + (w - 0.9)/2 if badge else x + w/2
        ax.text(t_x, y + h - 0.24, title, ha='center', va='center', 
                fontsize=title_size, fontweight='bold', fontfamily='DejaVu Sans', color=title_color)
        
        # Inner subtle divider line
        ax.plot([x + 0.12, x + w - 0.12], [y + h - 0.42, y + h - 0.42], color=border, lw=0.8, alpha=0.45)

        # Content items
        start_y = y + h - 0.64
        step_y = (h - 0.74) / max(len(items), 1)
        for i, text in enumerate(items):
            ax.text(x + 0.18, start_y - (i * step_y), text, ha='left', va='center', 
                    fontsize=body_size, fontfamily='DejaVu Sans', color='#1e293b')

    # =========================================================
    # LAYER 1: USER PERSONAS & ACTORS (Top: 8.80 to 10.45)
    # =========================================================
    rect_l1 = patches.FancyBboxPatch((0.5, 8.80), 15.0, 1.65, boxstyle="round,pad=0.12,rounding_size=0.10",
                                    facecolor='#f1f5f9', edgecolor='#64748b', linewidth=1.3, linestyle='--')
    ax.add_patch(rect_l1)
    ax.text(0.8, 10.25, "LAYER 1: USER PERSONAS & ENTRY TOUCHPOINTS (Who uses AEGIS AI?)", 
            ha='left', va='center', fontsize=9.5, fontweight='bold', color='#334155')

    draw_box(0.8, 8.95, 4.4, 1.15, '#eff6ff', '#3b82f6',
             "DEFI TRADER / RETAIL INVESTOR",
             ["• Pre-trade screening before executing DEX swaps",
              "• Check honeypot traps, sell locks & hidden taxes",
              "• Sub-second threat verification (<150ms)"], '#1d4ed8', 9.0, 7.8)

    draw_box(5.8, 8.95, 4.4, 1.15, '#faf5ff', '#8b5cf6',
             "SMART CONTRACT SECURITY AUDITOR",
             ["• Conduct deep on-chain vulnerability forensics",
              "• Inspect Explainable AI (XAI) feature attribution",
              "• Export cryptographic PDF dossiers for clients"], '#6d28d9', 9.0, 7.8)

    draw_box(10.8, 8.95, 4.4, 1.15, '#fefce8', '#eab308',
             "COMPLIANCE OFFICER / PROTOCOL ADMIN",
             ["• Track monitored token pools on live Watchlist",
              "• Receive instant WebSocket alerts on liquidity drains",
              "• Maintain audit trails & regulatory forensic proof"], '#a16207', 9.0, 7.8)

    # =========================================================
    # LAYER 2: USER EXPERIENCE & DASHBOARD (Middle-High: 6.25 to 8.45)
    # =========================================================
    rect_l2 = patches.FancyBboxPatch((0.5, 6.25), 15.0, 2.15, boxstyle="round,pad=0.12,rounding_size=0.10",
                                    facecolor='#ffffff', edgecolor='#0284c7', linewidth=1.5)
    ax.add_patch(rect_l2)
    ax.text(0.8, 8.22, "LAYER 2: USER EXPERIENCE & DASHBOARD TIER (What does the user interact with?)", 
            ha='left', va='center', fontsize=9.5, fontweight='bold', color='#0369a1')

    draw_box(0.8, 6.40, 2.7, 1.65, '#e0f2fe', '#0284c7',
             "1. Token Query Input",
             ["• Paste 0x Contract Address",
              "• Multi-Chain Network Dropdown",
              "  (ETH, BSC, Polygon, Arb, Base)",
              "• Instant Syntax & EOA Check",
              "• Instant 'Scan Token' Trigger"], '#0369a1', 8.5, 7.4)

    draw_box(3.8, 6.40, 2.8, 1.65, '#f0fdf4', '#16a34a',
             "2. Live Threat Scoreboard",
             ["• 0–100 Quantified Risk Rating",
              "• (Safe 0–40): Benign Token",
              "• (Suspicious 40–75): Elevated Risk",
              "• (Fraudulent 75–100): Critical Trap",
              "• Real-Time Radial Threat Gauge"], '#15803d', 8.5, 7.4)

    draw_box(6.9, 6.40, 2.9, 1.65, '#fdf2f8', '#db2777',
             "3. XAI Attribution Panel",
             ["• 'Why is this token flagged?'",
              "• Liquidity Lock %: (0% = High Risk)",
              "• Whale Entropy: (85% in Top 10)",
              "• Dynamic Transfer Tax Warning",
              "• Action Directive: 'DO NOT SWAP'"], '#be185d', 8.5, 7.4)

    draw_box(10.1, 6.40, 2.6, 1.65, '#fef3c7', '#d97706',
             "4. Watchlist & Alerts",
             ["• Real-Time Token Subscriptions",
              "• Live Liquidity Drift Monitoring",
              "• WebSocket Pop-Up Alerts",
              "• Automated Telegram Webhooks",
              "• Historical Risk Trajectory"], '#b45309', 8.5, 7.4)

    draw_box(13.0, 6.40, 2.3, 1.65, '#ede9fe', '#7c3aed',
             "5. PDF Dossier Export",
             ["• One-Click Instant Download",
              "• Executive Navy Theme",
              "• Confidential Watermark",
              "• Cryptographic Timestamp",
              "• Court/Audit Ready Report"], '#6d28d9', 8.5, 7.4)

    # =========================================================
    # LAYER 3: INTELLIGENCE & FORENSIC SERVICES (Middle-Low: 3.45 to 5.90)
    # =========================================================
    rect_l3 = patches.FancyBboxPatch((0.5, 3.45), 15.0, 2.45, boxstyle="round,pad=0.12,rounding_size=0.10",
                                    facecolor='#ffffff', edgecolor='#10b981', linewidth=1.5)
    ax.add_patch(rect_l3)
    ax.text(0.8, 5.72, "LAYER 3: AUTOMATED INTELLIGENCE & FORENSIC SERVICES (What runs under the hood?)", 
            ha='left', va='center', fontsize=9.5, fontweight='bold', color='#047857')

    draw_box(0.8, 3.60, 2.7, 1.95, '#ecfdf5', '#059669',
             "Bytecode RPC Validator",
             ["• Calls eth_getCode on Node RPC",
              "• Separates EOAs from Contracts",
              "• Validates contract init state",
              "• Redis Caching (<5ms lookup)",
              "• Multi-chain RPC error fallback",
              "• Rejects invalid addresses"], '#047857', 8.5, 7.3)

    draw_box(3.8, 3.60, 2.8, 1.95, '#ecfeff', '#0891b2',
             "13-Feature Extraction",
             ["• DEX Pool Depth & LP Lock %",
              "• Creator / Deployer Balance %",
              "• Top 10 Whale Concentration",
              "• Buy / Sell Fee Tax Rates (%)",
              "• Dynamic Tax Upper-Bound Check",
              "• Mint / Blacklist Function Flag"], '#0e7490', 8.5, 7.3)

    draw_box(6.9, 3.60, 2.9, 1.95, '#f0fdf4', '#16a34a',
             "Random Forest Classifier",
             ["• 96.45% F1-Score & 96.39% AUC",
              "• Stratified K-Fold CV Validated",
              "• SHAP / Feature Weight Attribution",
              "• Calibrated Probability Output",
              "• Explains risk in plain English",
              "• Sub-150ms inference latency"], '#15803d', 8.5, 7.3)

    draw_box(10.1, 3.60, 2.6, 1.95, '#fff1f2', '#e11d48',
             "Mempool Guard",
             ["• WebSocket JSON-RPC Filter",
              "• Real-time pending tx listener",
              "• Sniffs router.removeLiquidity()",
              "• Zero-day frontrun interception",
              "• Emits instant WebSocket push",
              "• Pre-block confirmation alert"], '#be123c', 8.5, 7.3, badge="REVIEW-II")

    draw_box(13.0, 3.60, 2.3, 1.95, '#fdf4ff', '#a855f7',
             "Executive PDF Engine",
             ["• ReportLab 5.0 Two-Pass Engine",
              "• NumberedCanvas Page Numbers",
              "• Dynamic Risk Level Badges",
              "• Formatted 13-Feature Tables",
              "• Actionable Advice for Trader",
              "• Archival Compliance Dossier"], '#7e22ce', 8.5, 7.3)

    # =========================================================
    # LAYER 4: BLOCKCHAIN & DATA SOURCES (Bottom-Low: 1.65 to 3.10)
    # =========================================================
    rect_l4 = patches.FancyBboxPatch((0.5, 1.65), 15.0, 1.45, boxstyle="round,pad=0.12,rounding_size=0.10",
                                    facecolor='#f8fafc', edgecolor='#64748b', linewidth=1.3, linestyle=':')
    ax.add_patch(rect_l4)
    ax.text(0.8, 2.92, "LAYER 4: DECENTRALIZED DATA & BLOCKCHAIN INFRASTRUCTURE (Where is truth verified?)", 
            ha='left', va='center', fontsize=9.5, fontweight='bold', color='#475569')

    draw_box(0.8, 1.78, 4.4, 0.98, '#f1f5f9', '#475569',
             "Multi-Chain EVM RPC Nodes",
             ["• Ethereum Mainnet | BNB Smart Chain (BSC)",
              "• Polygon PoS | Arbitrum One | Base Layer-2"], '#334155', 8.5, 7.4)

    draw_box(5.8, 1.78, 4.4, 0.98, '#f8fafc', '#475569',
             "Decentralized Exchanges (DEXs)",
             ["• Uniswap V2 & V3 Factory, Router & Pool Reserves",
              "• PancakeSwap V2 & V3 Router Liquidity Providers"], '#334155', 8.5, 7.4)

    draw_box(10.8, 1.78, 4.4, 0.98, '#f1f5f9', '#475569',
             "Explorers & Threat Intel",
             ["• Etherscan / BscScan Contract Verification APIs",
              "• Tornado Cash & Railgun Mixer Sanction Lists"], '#334155', 8.5, 7.4)

    # =========================================================
    # LAYER 5: USER OUTCOMES & VALUE DELIVERED (Bottom: 0.15 to 1.35)
    # =========================================================
    rect_l5 = patches.FancyBboxPatch((0.5, 0.15), 15.0, 1.20, boxstyle="round,pad=0.12,rounding_size=0.10",
                                    facecolor='#0f172a', edgecolor='#38bdf8', linewidth=1.8)
    ax.add_patch(rect_l5)
    ax.text(8.0, 1.05, "USER OUTCOMES & VALUE DELIVERED (What the user receives from AEGIS AI)", 
            ha='center', va='center', fontsize=10.5, fontweight='bold', color='#38bdf8')
    
    outcomes = (
        "✔ PRE-TRADE CAPITAL PROTECTION: Eliminates 100% of losses from honeypots, mint traps & liquidity-removal rug pulls\n"
        "✔ SUB-150ms DECISION SUPPORT: Delivers instant verdict before user clicks 'Swap' on Uniswap or PancakeSwap\n"
        "✔ EXPLAINABLE AI TRANSPARENCY: Human-readable security reasons ('Why is it unsafe?') replace black-box scores\n"
        "✔ VERIFIED AUDIT EVIDENCE: Professional dated PDF dossiers for institutional due diligence and fraud reports"
    )
    ax.text(8.0, 0.52, outcomes, ha='center', va='center', 
            fontsize=8.5, fontweight='bold', fontfamily='DejaVu Sans', color='#f8fafc', linespacing=1.45)

    # =========================================================
    # DIRECTIONAL FLOW CONNECTORS (User Journey)
    # =========================================================
    arr_user = dict(arrowstyle="->,head_length=0.35,head_width=0.22", color="#2563eb", lw=1.8)
    arr_proc = dict(arrowstyle="->,head_length=0.35,head_width=0.22", color="#10b981", lw=1.8)
    arr_chain = dict(arrowstyle="<->,head_length=0.30,head_width=0.18", color="#64748b", lw=1.4, linestyle='--')
    arr_ret = dict(arrowstyle="->,head_length=0.35,head_width=0.22", color="#0284c7", lw=1.8)

    # Step 1: User -> Token Input
    ax.annotate("", xy=(2.15, 8.08), xytext=(2.15, 8.95), arrowprops=arr_user)
    ax.text(2.25, 8.52, "Step 1: Paste 0x Address", fontsize=7.8, fontweight='bold', color='#1d4ed8')

    # Step 1b: Admin -> Watchlist
    ax.annotate("", xy=(11.4, 8.08), xytext=(11.4, 8.95), arrowprops=arr_user)
    ax.text(11.5, 8.52, "Subscribe to Alerts", fontsize=7.8, fontweight='bold', color='#a16207')

    # Step 2: Token Input -> Bytecode Validator
    ax.annotate("", xy=(2.15, 5.58), xytext=(2.15, 6.40), arrowprops=arr_proc)
    ax.text(2.25, 6.00, "Step 2: Trigger Audit", fontsize=7.8, fontweight='bold', color='#047857')

    # Step 3: Layer 3 Internal Service Pipeline
    ax.annotate("", xy=(3.78, 4.55), xytext=(3.52, 4.55), arrowprops=arr_proc)
    ax.annotate("", xy=(6.88, 4.55), xytext=(6.62, 4.55), arrowprops=arr_proc)
    ax.annotate("", xy=(10.08, 4.55), xytext=(9.82, 4.55), arrowprops=arr_proc)
    ax.annotate("", xy=(12.98, 4.55), xytext=(12.72, 4.55), arrowprops=arr_proc)

    # Step 4: Layer 3 <-> Layer 4 Blockchain Data Queries
    ax.annotate("", xy=(2.15, 2.78), xytext=(2.15, 3.60), arrowprops=arr_chain)
    ax.annotate("", xy=(5.20, 2.78), xytext=(5.20, 3.60), arrowprops=arr_chain)

    # Step 5: Service outputs returned to User Dashboard
    # To Scoreboard
    ax.annotate("", xy=(5.20, 6.40), xytext=(5.20, 5.58), arrowprops=arr_ret)
    ax.text(5.30, 6.00, "Step 3: Risk Score", fontsize=7.8, fontweight='bold', color='#15803d')

    # To XAI Panel
    ax.annotate("", xy=(8.35, 6.40), xytext=(8.35, 5.58), arrowprops=arr_ret)
    ax.text(8.45, 6.00, "Step 4: XAI Reasons", fontsize=7.8, fontweight='bold', color='#db2777')

    # To PDF Export
    ax.annotate("", xy=(14.15, 6.40), xytext=(14.15, 5.58), arrowprops=arr_ret)
    ax.text(14.25, 6.00, "Step 5: PDF Dossier", fontsize=7.8, fontweight='bold', color='#7c3aed')

    # Step 6: Final Value Delivered to User
    ax.annotate("", xy=(8.0, 1.38), xytext=(8.0, 1.62), 
                arrowprops=dict(arrowstyle="->,head_length=0.4,head_width=0.25", color="#38bdf8", lw=2.2))

    plt.tight_layout()
    plt.savefig(output_png_path, dpi=300, bbox_inches='tight', facecolor=fig.get_facecolor(), edgecolor='none')
    plt.close()
    print(f"Generated clean User POV Architecture PNG: {output_png_path}")

if __name__ == "__main__":
    out_png = r"d:\finalyear project\User_Point_of_View_Architecture.png"
    generate_user_pov_architecture_image(out_png)
