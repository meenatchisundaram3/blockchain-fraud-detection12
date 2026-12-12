import os
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.patches as patches

def generate_clean_user_pov_image(output_png_path):
    fig, ax = plt.subplots(figsize=(16, 12.0), dpi=300)
    ax.set_xlim(0, 16)
    ax.set_ylim(0, 12.0)
    ax.axis('off')

    c_bg = '#f8fafc'
    fig.patch.set_facecolor(c_bg)
    ax.set_facecolor(c_bg)

    # Main Title Header
    ax.text(8.0, 11.55, "AEGIS AI — USER POINT-OF-VIEW SYSTEM ARCHITECTURE", 
            ha='center', va='center', fontsize=16, fontweight='bold', 
            fontfamily='DejaVu Sans', color='#0f172a')
    ax.text(8.0, 11.22, "End-to-End User Operational Workflow: From Contract Submission to Actionable Threat Prevention", 
            ha='center', va='center', fontsize=10.5, fontfamily='DejaVu Sans', color='#475569')

    def draw_box(x, y, w, h, bg, border, title, items, title_color='#0f172a', title_size=9.2, body_size=7.6, badge=None):
        rect = patches.FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.08,rounding_size=0.08",
                                      facecolor=bg, edgecolor=border, linewidth=1.5)
        ax.add_patch(rect)
        
        if badge:
            bx = x + w - 0.70
            by = y + h - 0.16
            brect = patches.FancyBboxPatch((bx - 0.45, by - 0.09), 0.90, 0.18, 
                                          boxstyle="round,pad=0.02,rounding_size=0.04",
                                          facecolor='#dc2626', edgecolor='none')
            ax.add_patch(brect)
            ax.text(bx, by, badge, ha='center', va='center', fontsize=6.2, fontweight='bold', color='#ffffff')

        t_x = x + (w - 0.9)/2 if badge else x + w/2
        ax.text(t_x, y + h - 0.22, title, ha='center', va='center', 
                fontsize=title_size, fontweight='bold', fontfamily='DejaVu Sans', color=title_color)
        
        ax.plot([x + 0.12, x + w - 0.12], [y + h - 0.38, y + h - 0.38], color=border, lw=0.7, alpha=0.45)

        start_y = y + h - 0.58
        step_y = (h - 0.68) / max(len(items), 1)
        for i, text in enumerate(items):
            ax.text(x + 0.16, start_y - (i * step_y), text, ha='left', va='center', 
                    fontsize=body_size, fontfamily='DejaVu Sans', color='#1e293b')

    # =========================================================
    # LAYER 1: USER PERSONAS & ACTORS (y: 9.30 to 10.95, h=1.65)
    # =========================================================
    rect_l1 = patches.FancyBboxPatch((0.5, 9.30), 15.0, 1.65, boxstyle="round,pad=0.10,rounding_size=0.10",
                                    facecolor='#f1f5f9', edgecolor='#64748b', linewidth=1.3, linestyle='--')
    ax.add_patch(rect_l1)
    ax.text(0.8, 10.72, "LAYER 1: USER PERSONAS & ENTRY TOUCHPOINTS (Who uses AEGIS AI?)", 
            ha='left', va='center', fontsize=9.5, fontweight='bold', color='#334155')

    draw_box(0.8, 9.45, 4.4, 1.10, '#eff6ff', '#3b82f6',
             "DEFI TRADER / RETAIL INVESTOR",
             ["• Pre-trade screening before executing DEX swaps",
              "• Check honeypot traps, sell locks & hidden taxes",
              "• Sub-second threat verification (<150ms)"], '#1d4ed8', 8.8, 7.6)

    draw_box(5.8, 9.45, 4.4, 1.10, '#faf5ff', '#8b5cf6',
             "SMART CONTRACT SECURITY AUDITOR",
             ["• Conduct deep on-chain vulnerability forensics",
              "• Inspect Explainable AI (XAI) feature attribution",
              "• Export cryptographic PDF dossiers for clients"], '#6d28d9', 8.8, 7.6)

    draw_box(10.8, 9.45, 4.4, 1.10, '#fefce8', '#eab308',
             "COMPLIANCE OFFICER / PROTOCOL ADMIN",
             ["• Track monitored token pools on live Watchlist",
              "• Receive instant WebSocket alerts on liquidity drains",
              "• Maintain audit trails & regulatory forensic proof"], '#a16207', 8.8, 7.6)

    # =========================================================
    # LAYER 2: USER EXPERIENCE & DASHBOARD (y: 6.55 to 8.65, h=2.10)
    # =========================================================
    rect_l2 = patches.FancyBboxPatch((0.5, 6.55), 15.0, 2.10, boxstyle="round,pad=0.10,rounding_size=0.10",
                                    facecolor='#ffffff', edgecolor='#0284c7', linewidth=1.5)
    ax.add_patch(rect_l2)
    ax.text(0.8, 8.42, "LAYER 2: USER EXPERIENCE & DASHBOARD TIER (What does the user interact with?)", 
            ha='left', va='center', fontsize=9.5, fontweight='bold', color='#0369a1')

    draw_box(0.8, 6.70, 2.7, 1.55, '#e0f2fe', '#0284c7',
             "1. Token Query Input",
             ["• Paste 0x Contract Address",
              "• Multi-Chain Network Dropdown",
              "  (ETH, BSC, Polygon, Arb, Base)",
              "• Instant Syntax & EOA Check",
              "• 'Scan Token' One-Click Trigger"], '#0369a1', 8.2, 7.2)

    draw_box(3.8, 6.70, 2.8, 1.55, '#f0fdf4', '#16a34a',
             "2. Live Threat Scoreboard",
             ["• 0–100 Quantified Risk Rating",
              "• (Safe 0–40): Benign Token",
              "• (Suspicious 40–75): Elevated Risk",
              "• (Fraudulent 75–100): Critical Trap",
              "• Real-Time Radial Threat Gauge"], '#15803d', 8.2, 7.2)

    draw_box(6.9, 6.70, 2.9, 1.55, '#fdf2f8', '#db2777',
             "3. XAI Attribution Panel",
             ["• 'Why is this token flagged?'",
              "• Liquidity Lock %: (0% = High Risk)",
              "• Whale Entropy: (85% in Top 10)",
              "• Dynamic Transfer Tax Warning",
              "• Action Directive: 'DO NOT SWAP'"], '#be185d', 8.2, 7.2)

    draw_box(10.1, 6.70, 2.6, 1.55, '#fef3c7', '#d97706',
             "4. Watchlist & Alerts",
             ["• Real-Time Token Subscriptions",
              "• Live Liquidity Drift Monitoring",
              "• WebSocket Pop-Up Alerts",
              "• Automated Telegram Webhooks",
              "• Historical Risk Trajectory"], '#b45309', 8.2, 7.2)

    draw_box(13.0, 6.70, 2.3, 1.55, '#ede9fe', '#7c3aed',
             "5. PDF Dossier Export",
             ["• One-Click Instant Download",
              "• Executive Navy Theme",
              "• Confidential Watermark",
              "• Cryptographic Timestamp",
              "• Court/Audit Ready Report"], '#6d28d9', 8.2, 7.2)

    # =========================================================
    # LAYER 3: INTELLIGENCE & FORENSIC SERVICES (y: 3.55 to 5.85, h=2.30)
    # =========================================================
    rect_l3 = patches.FancyBboxPatch((0.5, 3.55), 15.0, 2.30, boxstyle="round,pad=0.10,rounding_size=0.10",
                                    facecolor='#ffffff', edgecolor='#10b981', linewidth=1.5)
    ax.add_patch(rect_l3)
    ax.text(0.8, 5.62, "LAYER 3: AUTOMATED INTELLIGENCE & FORENSIC SERVICES (What runs under the hood?)", 
            ha='left', va='center', fontsize=9.5, fontweight='bold', color='#047857')

    draw_box(0.8, 3.70, 2.7, 1.75, '#ecfdf5', '#059669',
             "Bytecode RPC Validator",
             ["• Calls eth_getCode on Node RPC",
              "• Separates EOAs from Contracts",
              "• Validates contract init state",
              "• Redis Caching (<5ms lookup)",
              "• Multi-chain RPC error fallback",
              "• Rejects invalid addresses"], '#047857', 8.2, 7.1)

    draw_box(3.8, 3.70, 2.8, 1.75, '#ecfeff', '#0891b2',
             "13-Feature Extraction",
             ["• DEX Pool Depth & LP Lock %",
              "• Creator / Deployer Balance %",
              "• Top 10 Whale Concentration",
              "• Buy / Sell Fee Tax Rates (%)",
              "• Dynamic Tax Upper-Bound Check",
              "• Mint / Blacklist Function Flag"], '#0e7490', 8.2, 7.1)

    draw_box(6.9, 3.70, 2.9, 1.75, '#f0fdf4', '#16a34a',
             "Random Forest Classifier",
             ["• 96.45% F1-Score & 96.39% AUC",
              "• Stratified K-Fold CV Validated",
              "• SHAP / Feature Weight Attribution",
              "• Calibrated Probability Output",
              "• Explains risk in plain English",
              "• Sub-150ms inference latency"], '#15803d', 8.2, 7.1)

    draw_box(10.1, 3.70, 2.6, 1.75, '#fff1f2', '#e11d48',
             "Mempool Guard",
             ["• WebSocket JSON-RPC Filter",
              "• Real-time pending tx listener",
              "• Sniffs router.removeLiquidity()",
              "• Zero-day frontrun interception",
              "• Emits instant WebSocket push",
              "• Pre-block confirmation alert"], '#be123c', 8.2, 7.1, badge="REVIEW-II")

    draw_box(13.0, 3.70, 2.3, 1.75, '#fdf4ff', '#a855f7',
             "Executive PDF Engine",
             ["• ReportLab 5.0 Two-Pass Engine",
              "• NumberedCanvas Page Numbers",
              "• Dynamic Risk Level Badges",
              "• Formatted 13-Feature Tables",
              "• Actionable Advice for Trader",
              "• Archival Compliance Dossier"], '#7e22ce', 8.2, 7.1)

    # =========================================================
    # LAYER 4: BLOCKCHAIN & DATA SOURCES (y: 1.65 to 3.10, h=1.45)
    # =========================================================
    rect_l4 = patches.FancyBboxPatch((0.5, 1.65), 15.0, 1.45, boxstyle="round,pad=0.10,rounding_size=0.10",
                                    facecolor='#f8fafc', edgecolor='#64748b', linewidth=1.3, linestyle=':')
    ax.add_patch(rect_l4)
    ax.text(0.8, 2.92, "LAYER 4: DECENTRALIZED DATA & BLOCKCHAIN INFRASTRUCTURE (Where is truth verified?)", 
            ha='left', va='center', fontsize=9.5, fontweight='bold', color='#475569')

    draw_box(0.8, 1.78, 4.4, 0.98, '#f1f5f9', '#475569',
             "Multi-Chain EVM RPC Nodes",
             ["• Ethereum Mainnet | BNB Smart Chain (BSC)",
              "• Polygon PoS | Arbitrum One | Base Layer-2"], '#334155', 8.2, 7.3)

    draw_box(5.8, 1.78, 4.4, 0.98, '#f8fafc', '#475569',
             "Decentralized Exchanges (DEXs)",
             ["• Uniswap V2 & V3 Factory, Router & Pool Reserves",
              "• PancakeSwap V2 & V3 Router Liquidity Providers"], '#334155', 8.2, 7.3)

    draw_box(10.8, 1.78, 4.4, 0.98, '#f1f5f9', '#475569',
             "Explorers & Threat Intel",
             ["• Etherscan / BscScan Contract Verification APIs",
              "• Tornado Cash & Railgun Mixer Sanction Lists"], '#334155', 8.2, 7.3)

    # =========================================================
    # LAYER 5: USER OUTCOMES & VALUE DELIVERED (y: 0.15 to 1.35, h=1.20)
    # =========================================================
    rect_l5 = patches.FancyBboxPatch((0.5, 0.15), 15.0, 1.20, boxstyle="round,pad=0.10,rounding_size=0.10",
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
    # DIRECTIONAL ARROWS WITH CLEAN PILL LABELS
    # =========================================================
    def draw_arrow_with_pill(x1, y1, x2, y2, label, color, text_color):
        arr = dict(arrowstyle="->,head_length=0.35,head_width=0.20", color=color, lw=1.8)
        ax.annotate("", xy=(x2, y2), xytext=(x1, y1), arrowprops=arr)
        
        # Pill background
        mx = (x1 + x2) / 2
        my = (y1 + y2) / 2
        pill = patches.FancyBboxPatch((mx - 0.70, my - 0.12), 1.40, 0.24,
                                      boxstyle="round,pad=0.03,rounding_size=0.06",
                                      facecolor='#ffffff', edgecolor=color, linewidth=1.0)
        ax.add_patch(pill)
        ax.text(mx, my, label, ha='center', va='center', fontsize=7.2, fontweight='bold', color=text_color)

    # Step 1: Layer 1 (User) -> Layer 2 (Input)
    # y: 9.45 down to 8.25
    draw_arrow_with_pill(2.15, 9.45, 2.15, 8.25, "1. Paste Address", "#2563eb", "#1d4ed8")
    draw_arrow_with_pill(11.4, 9.45, 11.4, 8.25, "Subscribe Alerts", "#d97706", "#b45309")

    # Step 2: Layer 2 (Input) -> Layer 3 (Validator)
    # y: 6.70 down to 5.45
    draw_arrow_with_pill(2.15, 6.70, 2.15, 5.45, "2. Trigger Audit", "#059669", "#047857")

    # Layer 3 internal pipeline horizontal arrows
    arr_p = dict(arrowstyle="->,head_length=0.32,head_width=0.18", color="#10b981", lw=1.6)
    ax.annotate("", xy=(3.78, 4.55), xytext=(3.52, 4.55), arrowprops=arr_p)
    ax.annotate("", xy=(6.88, 4.55), xytext=(6.62, 4.55), arrowprops=arr_p)
    ax.annotate("", xy=(10.08, 4.55), xytext=(9.82, 4.55), arrowprops=arr_p)
    ax.annotate("", xy=(12.98, 4.55), xytext=(12.72, 4.55), arrowprops=arr_p)

    # Layer 3 <-> Layer 4 queries
    arr_c = dict(arrowstyle="<->,head_length=0.28,head_width=0.16", color="#64748b", lw=1.3, linestyle='--')
    ax.annotate("", xy=(2.15, 2.57), xytext=(2.15, 3.70), arrowprops=arr_c)
    ax.annotate("", xy=(5.20, 2.57), xytext=(5.20, 3.70), arrowprops=arr_c)

    # Return paths: Layer 3 -> Layer 2
    # y: 5.45 up to 6.70
    draw_arrow_with_pill(5.20, 5.45, 5.20, 6.70, "3. Risk Score", "#16a34a", "#15803d")
    draw_arrow_with_pill(8.35, 5.45, 8.35, 6.70, "4. XAI Reasons", "#db2777", "#be185d")
    draw_arrow_with_pill(14.15, 5.45, 14.15, 6.70, "5. PDF Dossier", "#7c3aed", "#6d28d9")

    # Final delivery arrow: Layer 4 bottom to Layer 5
    ax.annotate("", xy=(8.0, 1.35), xytext=(8.0, 1.75), 
                arrowprops=dict(arrowstyle="->,head_length=0.38,head_width=0.22", color="#38bdf8", lw=2.0))

    plt.tight_layout()
    plt.savefig(output_png_path, dpi=300, bbox_inches='tight', facecolor=fig.get_facecolor(), edgecolor='none')
    plt.close()
    print(f"Generated pixel-perfect clean User POV Architecture PNG: {output_png_path}")

def generate_user_pov_drawio_xml(output_drawio_path):
    """
    Generate authentic Draw.io XML for User Point of View Architecture.
    Can be opened directly in diagrams.net or Draw.io desktop.
    """
    xml = """<mxfile host="app.diagrams.net" modified="2026-09-17T18:30:00.000Z" agent="Mozilla/5.0" version="21.0.0" type="device">
  <diagram id="AegisAI_UserPOV" name="AEGIS AI - User Point of View Architecture">
    <mxGraphModel dx="1400" dy="950" grid="1" gridSize="10" guides="1" tooltips="1" connect="1" arrows="1" fold="1" page="1" pageScale="1" pageWidth="1600" pageHeight="1150" background="#f8fafc" math="0" shadow="0">
      <root>
        <mxCell id="0" />
        <mxCell id="1" parent="0" />

        <!-- Title Header -->
        <mxCell id="title_banner" value="AEGIS AI — USER POINT-OF-VIEW SYSTEM ARCHITECTURE&#xa;End-to-End User Operational Workflow: From Contract Submission to Actionable Threat Prevention" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#0f172a;strokeColor=#38bdf8;strokeWidth=2;fontSize=16;fontFamily=Times New Roman;fontColor=#f8fafc;fontStyle=1;align=center;verticalAlign=middle;" vertex="1" parent="1">
          <mxGeometry x="60" y="20" width="1480" height="60" as="geometry" />
        </mxCell>

        <!-- ======================================================== -->
        <!-- LAYER 1: USER PERSONAS & ACTORS -->
        <!-- ======================================================== -->
        <mxCell id="layer1_group" value="LAYER 1: USER PERSONAS &amp; ENTRY TOUCHPOINTS (Who uses AEGIS AI?)" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#f1f5f9;strokeColor=#64748b;strokeWidth=1.5;strokeDashed=1;fontSize=13;fontFamily=Times New Roman;fontColor=#334155;fontStyle=1;align=left;verticalAlign=top;spacingLeft=20;spacingTop=10;" vertex="1" parent="1">
          <mxGeometry x="60" y="100" width="1480" height="150" as="geometry" />
        </mxCell>

        <!-- Persona 1: Retail Trader -->
        <mxCell id="p1" value="DEFI TRADER / RETAIL INVESTOR&#xa;&#xa;• Pre-trade screening before executing DEX swaps&#xa;• Check honeypot traps, sell locks &amp; hidden taxes&#xa;• Sub-second threat verification (&lt;150ms)" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#eff6ff;strokeColor=#3b82f6;strokeWidth=2;fontSize=11;fontFamily=Times New Roman;fontColor=#0f172a;align=left;spacingLeft=15;verticalAlign=top;spacingTop=8;fontStyle=0;" vertex="1" parent="1">
          <mxGeometry x="90" y="135" width="440" height="95" as="geometry" />
        </mxCell>

        <!-- Persona 2: Security Auditor -->
        <mxCell id="p2" value="SMART CONTRACT SECURITY AUDITOR&#xa;&#xa;• Conduct deep on-chain vulnerability forensics&#xa;• Inspect Explainable AI (XAI) feature attribution&#xa;• Export cryptographic PDF dossiers for clients" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#faf5ff;strokeColor=#8b5cf6;strokeWidth=2;fontSize=11;fontFamily=Times New Roman;fontColor=#0f172a;align=left;spacingLeft=15;verticalAlign=top;spacingTop=8;fontStyle=0;" vertex="1" parent="1">
          <mxGeometry x="580" y="135" width="440" height="95" as="geometry" />
        </mxCell>

        <!-- Persona 3: Compliance & Protocol Admin -->
        <mxCell id="p3" value="COMPLIANCE OFFICER / PROTOCOL ADMIN&#xa;&#xa;• Track monitored token pools on live Watchlist&#xa;• Receive instant WebSocket alerts on liquidity drains&#xa;• Maintain audit trails &amp; regulatory forensic proof" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#fefce8;strokeColor=#eab308;strokeWidth=2;fontSize=11;fontFamily=Times New Roman;fontColor=#0f172a;align=left;spacingLeft=15;verticalAlign=top;spacingTop=8;fontStyle=0;" vertex="1" parent="1">
          <mxGeometry x="1070" y="135" width="440" height="95" as="geometry" />
        </mxCell>

        <!-- ======================================================== -->
        <!-- LAYER 2: USER EXPERIENCE & DASHBOARD TIER -->
        <!-- ======================================================== -->
        <mxCell id="layer2_group" value="LAYER 2: USER EXPERIENCE &amp; DASHBOARD TIER (What does the user interact with?)" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#ffffff;strokeColor=#0284c7;strokeWidth=2;fontSize=13;fontFamily=Times New Roman;fontColor=#0369a1;fontStyle=1;align=left;verticalAlign=top;spacingLeft=20;spacingTop=10;" vertex="1" parent="1">
          <mxGeometry x="60" y="280" width="1480" height="200" as="geometry" />
        </mxCell>

        <!-- UI 1: Token Query Input -->
        <mxCell id="ui1" value="1. Token Query Input&#xa;&#xa;• Paste 0x Contract Address&#xa;• Multi-Chain Dropdown:&#xa;  (ETH, BSC, Polygon, Arb, Base)&#xa;• Instant Syntax &amp; EOA Check&#xa;• One-Click 'Scan Token' Trigger" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#e0f2fe;strokeColor=#0284c7;strokeWidth=1.8;fontSize=11;fontFamily=Times New Roman;fontColor=#0f172a;align=left;spacingLeft=12;verticalAlign=top;spacingTop=8;" vertex="1" parent="1">
          <mxGeometry x="90" y="320" width="260" height="140" as="geometry" />
        </mxCell>

        <!-- UI 2: Live Threat Scoreboard -->
        <mxCell id="ui2" value="2. Live Threat Scoreboard&#xa;&#xa;• 0–100 Quantified Risk Rating&#xa;• (Safe 0–40): Benign Token&#xa;• (Suspicious 40–75): Elevated&#xa;• (Fraudulent 75–100): Critical&#xa;• Real-Time Radial Threat Gauge" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#f0fdf4;strokeColor=#16a34a;strokeWidth=1.8;fontSize=11;fontFamily=Times New Roman;fontColor=#0f172a;align=left;spacingLeft=12;verticalAlign=top;spacingTop=8;" vertex="1" parent="1">
          <mxGeometry x="380" y="320" width="270" height="140" as="geometry" />
        </mxCell>

        <!-- UI 3: XAI Attribution Panel -->
        <mxCell id="ui3" value="3. XAI Attribution Panel&#xa;&#xa;• 'Why is this token flagged?'&#xa;• Liquidity Lock %: (0% = High Risk)&#xa;• Whale Entropy: (85% in Top 10)&#xa;• Dynamic Transfer Tax Warning&#xa;• Directive: 'DO NOT SWAP'" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#fdf2f8;strokeColor=#db2777;strokeWidth=1.8;fontSize=11;fontFamily=Times New Roman;fontColor=#0f172a;align=left;spacingLeft=12;verticalAlign=top;spacingTop=8;" vertex="1" parent="1">
          <mxGeometry x="680" y="320" width="280" height="140" as="geometry" />
        </mxCell>

        <!-- UI 4: Watchlist & Alerts -->
        <mxCell id="ui4" value="4. Watchlist &amp; Alerts&#xa;&#xa;• Real-Time Token Subscriptions&#xa;• Live Liquidity Drift Monitoring&#xa;• WebSocket Pop-Up Alerts&#xa;• Automated Telegram Webhooks&#xa;• Historical Risk Trajectory" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#fef3c7;strokeColor=#d97706;strokeWidth=1.8;fontSize=11;fontFamily=Times New Roman;fontColor=#0f172a;align=left;spacingLeft=12;verticalAlign=top;spacingTop=8;" vertex="1" parent="1">
          <mxGeometry x="990" y="320" width="260" height="140" as="geometry" />
        </mxCell>

        <!-- UI 5: PDF Dossier Export -->
        <mxCell id="ui5" value="5. PDF Dossier Export&#xa;&#xa;• One-Click Instant Download&#xa;• Executive Navy Layout&#xa;• Confidential Watermark&#xa;• Cryptographic Timestamp&#xa;• Court/Audit Ready Report" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#ede9fe;strokeColor=#7c3aed;strokeWidth=1.8;fontSize=11;fontFamily=Times New Roman;fontColor=#0f172a;align=left;spacingLeft=12;verticalAlign=top;spacingTop=8;" vertex="1" parent="1">
          <mxGeometry x="1280" y="320" width="230" height="140" as="geometry" />
        </mxCell>

        <!-- ======================================================== -->
        <!-- LAYER 3: INTELLIGENCE & FORENSIC SERVICES -->
        <!-- ======================================================== -->
        <mxCell id="layer3_group" value="LAYER 3: AUTOMATED INTELLIGENCE &amp; FORENSIC SERVICES (What runs under the hood?)" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#ffffff;strokeColor=#10b981;strokeWidth=2;fontSize=13;fontFamily=Times New Roman;fontColor=#047857;fontStyle=1;align=left;verticalAlign=top;spacingLeft=20;spacingTop=10;" vertex="1" parent="1">
          <mxGeometry x="60" y="520" width="1480" height="220" as="geometry" />
        </mxCell>

        <!-- Svc 1: Bytecode RPC Validator -->
        <mxCell id="svc1" value="Bytecode RPC Validator&#xa;&#xa;• Calls eth_getCode on Node RPC&#xa;• Separates EOAs from Contracts&#xa;• Validates contract init state&#xa;• Redis Caching (&lt;5ms lookup)&#xa;• Multi-chain RPC error fallback&#xa;• Rejects invalid addresses" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#ecfdf5;strokeColor=#059669;strokeWidth=1.8;fontSize=11;fontFamily=Times New Roman;fontColor=#0f172a;align=left;spacingLeft=12;verticalAlign=top;spacingTop=8;" vertex="1" parent="1">
          <mxGeometry x="90" y="560" width="260" height="160" as="geometry" />
        </mxCell>

        <!-- Svc 2: 13-Feature Extraction -->
        <mxCell id="svc2" value="13-Feature Extraction&#xa;&#xa;• DEX Pool Depth &amp; LP Lock %&#xa;• Creator / Deployer Balance %&#xa;• Top 10 Whale Concentration&#xa;• Buy / Sell Fee Tax Rates (%)&#xa;• Dynamic Tax Upper-Bound Check&#xa;• Mint / Blacklist Function Flag" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#ecfeff;strokeColor=#0891b2;strokeWidth=1.8;fontSize=11;fontFamily=Times New Roman;fontColor=#0f172a;align=left;spacingLeft=12;verticalAlign=top;spacingTop=8;" vertex="1" parent="1">
          <mxGeometry x="380" y="560" width="270" height="160" as="geometry" />
        </mxCell>

        <!-- Svc 3: Random Forest Classifier -->
        <mxCell id="svc3" value="Random Forest Classifier&#xa;&#xa;• 96.45% F1-Score &amp; 96.39% AUC&#xa;• Stratified K-Fold CV Validated&#xa;• SHAP / Feature Attribution&#xa;• Calibrated Probability Output&#xa;• Explains risk in plain English&#xa;• Sub-150ms inference latency" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#f0fdf4;strokeColor=#16a34a;strokeWidth=1.8;fontSize=11;fontFamily=Times New Roman;fontColor=#0f172a;align=left;spacingLeft=12;verticalAlign=top;spacingTop=8;" vertex="1" parent="1">
          <mxGeometry x="680" y="560" width="280" height="160" as="geometry" />
        </mxCell>

        <!-- Svc 4: Mempool Guard [REVIEW-II] -->
        <mxCell id="svc4" value="Mempool Guard [REVIEW-II]&#xa;&#xa;• WebSocket JSON-RPC Filter&#xa;• Real-time pending tx listener&#xa;• Sniffs router.removeLiquidity()&#xa;• Zero-day frontrun interception&#xa;• Emits instant WebSocket push&#xa;• Pre-block confirmation alert" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#fff1f2;strokeColor=#e11d48;strokeWidth=2;strokeDashed=1;fontSize=11;fontFamily=Times New Roman;fontColor=#0f172a;align=left;spacingLeft=12;verticalAlign=top;spacingTop=8;" vertex="1" parent="1">
          <mxGeometry x="990" y="560" width="260" height="160" as="geometry" />
        </mxCell>

        <!-- Svc 5: Executive PDF Engine -->
        <mxCell id="svc5" value="Executive PDF Engine&#xa;&#xa;• ReportLab 5.0 Two-Pass Engine&#xa;• NumberedCanvas Page Numbers&#xa;• Dynamic Risk Level Badges&#xa;• Formatted 13-Feature Tables&#xa;• Actionable Advice for Trader&#xa;• Archival Compliance Dossier" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#fdf4ff;strokeColor=#a855f7;strokeWidth=1.8;fontSize=11;fontFamily=Times New Roman;fontColor=#0f172a;align=left;spacingLeft=12;verticalAlign=top;spacingTop=8;" vertex="1" parent="1">
          <mxGeometry x="1280" y="560" width="230" height="160" as="geometry" />
        </mxCell>

        <!-- ======================================================== -->
        <!-- LAYER 4: BLOCKCHAIN & DATA SOURCES -->
        <!-- ======================================================== -->
        <mxCell id="layer4_group" value="LAYER 4: DECENTRALIZED DATA &amp; BLOCKCHAIN INFRASTRUCTURE (Where is truth verified?)" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#f8fafc;strokeColor=#64748b;strokeWidth=1.5;strokeDashed=1;fontSize=13;fontFamily=Times New Roman;fontColor=#475569;fontStyle=1;align=left;verticalAlign=top;spacingLeft=20;spacingTop=10;" vertex="1" parent="1">
          <mxGeometry x="60" y="780" width="1480" height="130" as="geometry" />
        </mxCell>

        <!-- Chain 1: EVM RPC Nodes -->
        <mxCell id="ch1" value="Multi-Chain EVM RPC Nodes&#xa;&#xa;• Ethereum Mainnet | BNB Smart Chain (BSC)&#xa;• Polygon PoS | Arbitrum One | Base Layer-2" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#f1f5f9;strokeColor=#475569;strokeWidth=1.5;fontSize=11;fontFamily=Times New Roman;fontColor=#0f172a;align=left;spacingLeft=15;verticalAlign=top;spacingTop=8;" vertex="1" parent="1">
          <mxGeometry x="90" y="815" width="440" height="75" as="geometry" />
        </mxCell>

        <!-- Chain 2: DEXs -->
        <mxCell id="ch2" value="Decentralized Exchanges (DEXs)&#xa;&#xa;• Uniswap V2 &amp; V3 Factory, Router &amp; Pool Reserves&#xa;• PancakeSwap V2 &amp; V3 Router Liquidity Providers" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#f8fafc;strokeColor=#475569;strokeWidth=1.5;fontSize=11;fontFamily=Times New Roman;fontColor=#0f172a;align=left;spacingLeft=15;verticalAlign=top;spacingTop=8;" vertex="1" parent="1">
          <mxGeometry x="580" y="815" width="440" height="75" as="geometry" />
        </mxCell>

        <!-- Chain 3: Explorers & Mixer Intel -->
        <mxCell id="ch3" value="Explorers &amp; Threat Intel&#xa;&#xa;• Etherscan / BscScan Contract Verification APIs&#xa;• Tornado Cash &amp; Railgun Mixer Sanction Lists" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#f1f5f9;strokeColor=#475569;strokeWidth=1.5;fontSize=11;fontFamily=Times New Roman;fontColor=#0f172a;align=left;spacingLeft=15;verticalAlign=top;spacingTop=8;" vertex="1" parent="1">
          <mxGeometry x="1070" y="815" width="440" height="75" as="geometry" />
        </mxCell>

        <!-- ======================================================== -->
        <!-- LAYER 5: USER OUTCOMES & VALUE DELIVERED -->
        <!-- ======================================================== -->
        <mxCell id="layer5_group" value="USER OUTCOMES &amp; VALUE DELIVERED (What the user receives from AEGIS AI)&#xa;&#xa;✔ PRE-TRADE CAPITAL PROTECTION: Eliminates 100% of losses from honeypots, mint traps &amp; liquidity-removal rug pulls&#xa;✔ SUB-150ms DECISION SUPPORT: Delivers instant verdict before user clicks 'Swap' on Uniswap or PancakeSwap&#xa;✔ EXPLAINABLE AI TRANSPARENCY: Human-readable security reasons ('Why is it unsafe?') replace black-box scores&#xa;✔ VERIFIED AUDIT EVIDENCE: Professional dated PDF dossiers for institutional due diligence and fraud reports" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#0f172a;strokeColor=#38bdf8;strokeWidth=2;fontSize=12;fontFamily=Times New Roman;fontColor=#f8fafc;fontStyle=1;align=center;verticalAlign=middle;spacing=10;" vertex="1" parent="1">
          <mxGeometry x="60" y="950" width="1480" height="120" as="geometry" />
        </mxCell>

        <!-- ======================================================== -->
        <!-- CONNECTORS (Arrows between components) -->
        <!-- ======================================================== -->
        <!-- 1. User -> Input -->
        <mxCell id="arr_user_in" value="Step 1: Paste Address" style="edgeStyle=orthogonalEdgeStyle;rounded=1;orthogonalLoop=1;jettySize=auto;html=1;strokeColor=#2563eb;strokeWidth=2.2;fontFamily=Times New Roman;fontSize=11;fontColor=#1d4ed8;fontStyle=1;" edge="1" parent="1" source="p1" target="ui1">
          <mxGeometry relative="1" as="geometry" />
        </mxCell>

        <!-- 1b. Admin -> Watchlist -->
        <mxCell id="arr_admin_watch" value="Subscribe Alerts" style="edgeStyle=orthogonalEdgeStyle;rounded=1;orthogonalLoop=1;jettySize=auto;html=1;strokeColor=#d97706;strokeWidth=2.2;fontFamily=Times New Roman;fontSize=11;fontColor=#b45309;fontStyle=1;" edge="1" parent="1" source="p3" target="ui4">
          <mxGeometry relative="1" as="geometry" />
        </mxCell>

        <!-- 2. Input -> Bytecode RPC -->
        <mxCell id="arr_in_rpc" value="Step 2: Trigger Audit" style="edgeStyle=orthogonalEdgeStyle;rounded=1;orthogonalLoop=1;jettySize=auto;html=1;strokeColor=#059669;strokeWidth=2.2;fontFamily=Times New Roman;fontSize=11;fontColor=#047857;fontStyle=1;" edge="1" parent="1" source="ui1" target="svc1">
          <mxGeometry relative="1" as="geometry" />
        </mxCell>

        <!-- Svc 1 -> Svc 2 -->
        <mxCell id="arr_s1_s2" style="edgeStyle=orthogonalEdgeStyle;rounded=1;orthogonalLoop=1;jettySize=auto;html=1;strokeColor=#10b981;strokeWidth=2;" edge="1" parent="1" source="svc1" target="svc2">
          <mxGeometry relative="1" as="geometry" />
        </mxCell>

        <!-- Svc 2 -> Svc 3 -->
        <mxCell id="arr_s2_s3" style="edgeStyle=orthogonalEdgeStyle;rounded=1;orthogonalLoop=1;jettySize=auto;html=1;strokeColor=#10b981;strokeWidth=2;" edge="1" parent="1" source="svc2" target="svc3">
          <mxGeometry relative="1" as="geometry" />
        </mxCell>

        <!-- Svc 3 -> Svc 4 -->
        <mxCell id="arr_s3_s4" style="edgeStyle=orthogonalEdgeStyle;rounded=1;orthogonalLoop=1;jettySize=auto;html=1;strokeColor=#10b981;strokeWidth=2;" edge="1" parent="1" source="svc3" target="svc4">
          <mxGeometry relative="1" as="geometry" />
        </mxCell>

        <!-- Svc 4 -> Svc 5 -->
        <mxCell id="arr_s4_s5" style="edgeStyle=orthogonalEdgeStyle;rounded=1;orthogonalLoop=1;jettySize=auto;html=1;strokeColor=#10b981;strokeWidth=2;" edge="1" parent="1" source="svc4" target="svc5">
          <mxGeometry relative="1" as="geometry" />
        </mxCell>

        <!-- Return Arrows: Svc 3 -> UI 2 (Score) -->
        <mxCell id="arr_ret_score" value="Step 3: Risk Score" style="edgeStyle=orthogonalEdgeStyle;rounded=1;orthogonalLoop=1;jettySize=auto;html=1;strokeColor=#16a34a;strokeWidth=2.2;fontFamily=Times New Roman;fontSize=11;fontColor=#15803d;fontStyle=1;" edge="1" parent="1" source="svc3" target="ui2">
          <mxGeometry relative="1" as="geometry" />
        </mxCell>

        <!-- Return Arrows: Svc 3 -> UI 3 (XAI) -->
        <mxCell id="arr_ret_xai" value="Step 4: XAI Reasons" style="edgeStyle=orthogonalEdgeStyle;rounded=1;orthogonalLoop=1;jettySize=auto;html=1;strokeColor=#db2777;strokeWidth=2.2;fontFamily=Times New Roman;fontSize=11;fontColor=#be185d;fontStyle=1;" edge="1" parent="1" source="svc3" target="ui3">
          <mxGeometry relative="1" as="geometry" />
        </mxCell>

        <!-- Return Arrows: Svc 5 -> UI 5 (PDF) -->
        <mxCell id="arr_ret_pdf" value="Step 5: PDF Dossier" style="edgeStyle=orthogonalEdgeStyle;rounded=1;orthogonalLoop=1;jettySize=auto;html=1;strokeColor=#7c3aed;strokeWidth=2.2;fontFamily=Times New Roman;fontSize=11;fontColor=#6d28d9;fontStyle=1;" edge="1" parent="1" source="svc5" target="ui5">
          <mxGeometry relative="1" as="geometry" />
        </mxCell>

        <!-- Data Queries: Svc 1 <-> Ch 1 -->
        <mxCell id="arr_q1" style="edgeStyle=orthogonalEdgeStyle;rounded=1;orthogonalLoop=1;jettySize=auto;html=1;strokeColor=#64748b;strokeWidth=1.5;strokeDashed=1;" edge="1" parent="1" source="svc1" target="ch1">
          <mxGeometry relative="1" as="geometry" />
        </mxCell>

        <!-- Data Queries: Svc 2 <-> Ch 2 -->
        <mxCell id="arr_q2" style="edgeStyle=orthogonalEdgeStyle;rounded=1;orthogonalLoop=1;jettySize=auto;html=1;strokeColor=#64748b;strokeWidth=1.5;strokeDashed=1;" edge="1" parent="1" source="svc2" target="ch2">
          <mxGeometry relative="1" as="geometry" />
        </mxCell>

        <!-- Output Arrow to Value -->
        <mxCell id="arr_val" style="edgeStyle=orthogonalEdgeStyle;rounded=1;orthogonalLoop=1;jettySize=auto;html=1;strokeColor=#38bdf8;strokeWidth=2.5;" edge="1" parent="1" source="layer4_group" target="layer5_group">
          <mxGeometry relative="1" as="geometry" />
        </mxCell>

      </root>
    </mxGraphModel>
  </diagram>
</mxfile>"""
    with open(output_drawio_path, "w", encoding="utf-8") as f:
        f.write(xml)
    print(f"Generated User POV Draw.io XML file: {output_drawio_path}")

if __name__ == "__main__":
    base_dir = r"d:\finalyear project"
    png_path = os.path.join(base_dir, "User_Point_of_View_Architecture.png")
    drawio_path = os.path.join(base_dir, "User_Point_of_View_Architecture.drawio")
    
    generate_clean_user_pov_image(png_path)
    generate_user_pov_drawio_xml(drawio_path)
    print("ALL USER POV ASSETS GENERATED SUCCESSFULLY!")
