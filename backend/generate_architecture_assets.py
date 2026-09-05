import os
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.enum.shapes import MSO_SHAPE

def generate_architecture_image():
    """Render a crisp, publication-grade 5-tier architecture diagram as PNG."""
    fig, ax = plt.subplots(figsize=(14, 8.5), dpi=300)
    ax.set_xlim(0, 14)
    ax.set_ylim(0, 8.5)
    ax.axis('off')

    # Color definitions
    c_bg = '#f8fafc'
    c_navy = '#0f172a'
    c_blue = '#1e3a8a'
    c_tier1 = '#e0f2fe'  # light sky
    c_tier2 = '#ede9fe'  # light violet
    c_tier3 = '#fef3c7'  # light amber
    c_tier4 = '#dcfce7'  # light green
    c_tier5 = '#ffe4e6'  # light rose
    
    border_t1 = '#0284c7'
    border_t2 = '#7c3aed'
    border_t3 = '#d97706'
    border_t4 = '#16a34a'
    border_t5 = '#e11d48'

    # Background canvas
    fig.patch.set_facecolor(c_bg)
    ax.set_facecolor(c_bg)

    # Helper to draw rounded container box
    def draw_box(x, y, w, h, bg, border, label, subtext_list, title_color=c_navy):
        rect = patches.FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.15,rounding_size=0.12",
                                      facecolor=bg, edgecolor=border, linewidth=1.8)
        ax.add_patch(rect)
        
        # Header text
        ax.text(x + w/2, y + h - 0.28, label, ha='center', va='center', 
                fontsize=10, fontweight='bold', fontfamily='DejaVu Sans', color=title_color)
        
        # Subtext bullet items
        start_y = y + h - 0.65
        step_y = 0.32
        for i, text in enumerate(subtext_list):
            ax.text(x + 0.2, start_y - (i * step_y), f"• {text}", ha='left', va='center', 
                    fontsize=8.2, fontfamily='DejaVu Sans', color='#1e293b')

    # Tier 1: Presentation Tier
    draw_box(0.6, 5.2, 3.8, 2.1, c_tier1, border_t1, 
             "1. CLIENT & PRESENTATION TIER", 
             ["React 18 + Vite (TypeScript Engine)",
              "TailwindCSS Cyber-Security Theme",
              "Interactive Risk Gauges & Recharts",
              "Watchlist Drift Alerts & Token History",
              "Admin User & Audit Logs Grid UI"], border_t1)

    # Tier 2: Security & API Gateway
    draw_box(5.1, 5.2, 3.8, 2.1, c_tier2, border_t2,
             "2. SECURITY & API GATEWAY TIER",
             ["FastAPI Asynchronous Gateway (Uvicorn)",
              "JWT Access (60m) + Refresh Cookie (7d)",
              "SlowAPI Token-Bucket Rate Limiter",
              "CORS & Clickjacking Security Headers",
              "Audit Trail Action Logging Interceptor"], border_t2)

    # Tier 3: Blockchain & On-Chain RPC
    draw_box(9.6, 5.2, 3.8, 2.1, c_tier3, border_t3,
             "3. BLOCKCHAIN EXTRACTION TIER",
             ["Multi-Chain RPC Client (eth_getCode)",
              "Supported: ETH, BSC, Polygon, Arb, Base",
              "Etherscan Explorer Verified Source API",
              "CoinGecko DEX Liquidity & Volume API",
              "Tornado Cash / Railgun Mixer Tracker"], border_t3)

    # Tier 4: Machine Learning & Forensics Core
    draw_box(1.8, 2.4, 4.8, 2.2, c_tier4, border_t4,
             "4. AI / ML FORENSICS CORE",
             ["13-Feature Empirical Engineering Vector",
              "Random Forest Champion (1.000 F1 / AUC)",
              "Explainable AI (XAI) Attribution Engine",
              "Honeypot Trap & Transfer Tax Detection",
              "Wallet Behavior (Cyclic & Rapid Drain)"], border_t4)

    # Tier 5: Persistence & Service Tier
    draw_box(7.4, 2.4, 4.8, 2.2, c_tier5, border_t5,
             "5. PERSISTENCE & REPORTING TIER",
             ["SQLAlchemy ORM (PostgreSQL / SQLite)",
              "Background Task Queue (HTTP 202 Polling)",
              "ReportLab PDF Generator (NumberedCanvas)",
              "Executive Dark Navy (#0f172a) Layout",
              "45° Confidentiality Watermark Embed"], border_t5)

    # Output Block
    draw_box(4.0, 0.4, 6.0, 1.4, '#f1f5f9', '#64748b',
             "SYSTEM OUTPUT & AUDITOR ARTIFACTS",
             ["0-100 Quantified Threat Risk Score | Honeypot & Rug Pull Probabilities",
              "Explainable AI Natural Language Breakdown & Executive Action Directive",
              "Tamper-Evident Dated PDF Audit Dossier Download for Compliance Files"], '#334155')

    # Draw Directed Flow Arrows
    arrow_style = dict(arrowstyle="->,head_length=0.4,head_width=0.25", color="#2563eb", lw=1.6)
    
    # 1 -> 2
    ax.annotate("", xy=(5.05, 6.25), xytext=(4.45, 6.25), arrowprops=arrow_style)
    # 2 -> 3
    ax.annotate("", xy=(9.55, 6.25), xytext=(8.95, 6.25), arrowprops=arrow_style)
    
    # 3 -> 4
    ax.annotate("", xy=(6.65, 4.2), xytext=(10.5, 5.15),
                arrowprops=dict(arrowstyle="->,head_length=0.4,head_width=0.25", color="#16a34a", lw=1.6, connectionstyle="arc3,rad=0.2"))
    # 4 -> 5
    ax.annotate("", xy=(7.35, 3.5), xytext=(6.65, 3.5), arrowprops=arrow_style)

    # 4 & 5 -> Output
    ax.annotate("", xy=(7.0, 1.85), xytext=(7.0, 2.35), arrowprops=arrow_style)

    plt.tight_layout()
    img_path = os.path.abspath(os.path.join(os.path.dirname(__file__), "../Architecture_Diagram.png"))
    plt.savefig(img_path, dpi=300, bbox_inches='tight', facecolor=fig.get_facecolor(), edgecolor='none')
    plt.close()
    print(f"Architecture diagram PNG generated: {img_path}")
    return img_path

def generate_drawio_xml():
    """Generate authentic Draw.io XML file with all nodes, styles, and connecting arrows."""
    xml_content = """<mxfile host="app.diagrams.net" modified="2026-08-29T18:45:00.000Z" agent="Mozilla/5.0" version="21.0.0" type="device">
  <diagram id="AegisAI_Arch" name="Aegis AI System Architecture">
    <mxGraphModel dx="1200" dy="800" grid="1" gridSize="10" guides="1" tooltips="1" connect="1" arrows="1" fold="1" page="1" pageScale="1" pageWidth="1169" pageHeight="827" background="#f8fafc" math="0" shadow="0">
      <root>
        <mxCell id="0" />
        <mxCell id="1" parent="0" />

        <!-- Tier 1: Client / Presentation -->
        <mxCell id="t1" value="1. PRESENTATION &amp; CLIENT TIER&#xa;(React 18 + Vite + TypeScript)&#xa;&#xa;• Executive Security Dashboard&#xa;• Smart Contract Token Analyzer&#xa;• Wallet Forensic Tracer&#xa;• Watchlist &amp; Alert Management&#xa;• Admin Governance &amp; Audit Trail" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#e0f2fe;strokeColor=#0284c7;strokeWidth=2;fontSize=12;fontFamily=Times New Roman;fontColor=#0f172a;align=left;spacingLeft=15;verticalAlign=top;spacingTop=10;fontStyle=0;" vertex="1" parent="1">
          <mxGeometry x="50" y="100" width="280" height="180" as="geometry" />
        </mxCell>

        <!-- Tier 2: Security & API Gateway -->
        <mxCell id="t2" value="2. SECURITY &amp; API GATEWAY TIER&#xa;(FastAPI + Uvicorn Async)&#xa;&#xa;• REST API Gateway Router&#xa;• JWT Dual-Token (Access + Refresh)&#xa;• SlowAPI Rate Limiter &amp; DDoS Guard&#xa;• CORS &amp; Security Headers&#xa;• Audit Log Event Interceptor" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#ede9fe;strokeColor=#7c3aed;strokeWidth=2;fontSize=12;fontFamily=Times New Roman;fontColor=#0f172a;align=left;spacingLeft=15;verticalAlign=top;spacingTop=10;" vertex="1" parent="1">
          <mxGeometry x="440" y="100" width="280" height="180" as="geometry" />
        </mxCell>

        <!-- Tier 3: Blockchain Extraction -->
        <mxCell id="t3" value="3. BLOCKCHAIN EXTRACTION TIER&#xa;(Multi-Chain RPC + APIs)&#xa;&#xa;• Multi-Chain RPC (eth_getCode)&#xa;• Supported: ETH, BSC, Polygon, Arb, Base&#xa;• Etherscan Explorer Source API&#xa;• CoinGecko DEX Volume &amp; Liquidity&#xa;• Tornado Cash Mixer Tracker" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#fef3c7;strokeColor=#d97706;strokeWidth=2;fontSize=12;fontFamily=Times New Roman;fontColor=#0f172a;align=left;spacingLeft=15;verticalAlign=top;spacingTop=10;" vertex="1" parent="1">
          <mxGeometry x="830" y="100" width="290" height="180" as="geometry" />
        </mxCell>

        <!-- Tier 4: ML Core -->
        <mxCell id="t4" value="4. AI / ML FORENSICS CORE&#xa;(Scikit-Learn Random Forest Champion)&#xa;&#xa;• 13-Feature Empirical Feature Pipeline&#xa;• Random Forest Model (1.000 F1 / AUC)&#xa;• Explainable AI (XAI) Attribution Engine&#xa;• Honeypot &amp; Transfer Tax Detection&#xa;• Wallet Behavioral Heuristics" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#dcfce7;strokeColor=#16a34a;strokeWidth=2;fontSize=12;fontFamily=Times New Roman;fontColor=#0f172a;align=left;spacingLeft=15;verticalAlign=top;spacingTop=10;" vertex="1" parent="1">
          <mxGeometry x="150" y="340" width="370" height="180" as="geometry" />
        </mxCell>

        <!-- Tier 5: Persistence & Service -->
        <mxCell id="t5" value="5. DATA PERSISTENCE &amp; SERVICE TIER&#xa;(Database &amp; Executive PDF Engine)&#xa;&#xa;• SQLAlchemy ORM (PostgreSQL / SQLite)&#xa;• Async Background Worker (HTTP 202)&#xa;• ReportLab Executive PDF Generator&#xa;• NumberedCanvas Dynamic Page Watermark&#xa;• Watchlist Risk Drift Evaluation Engine" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#ffe4e6;strokeColor=#e11d48;strokeWidth=2;fontSize=12;fontFamily=Times New Roman;fontColor=#0f172a;align=left;spacingLeft=15;verticalAlign=top;spacingTop=10;" vertex="1" parent="1">
          <mxGeometry x="640" y="340" width="370" height="180" as="geometry" />
        </mxCell>

        <!-- Output Tier -->
        <mxCell id="out" value="SYSTEM OUTPUT &amp; AUDITOR DELIVERABLES&#xa;• 0–100 Normalized Fraud Risk Rating Index | Honeypot &amp; Rug-Pull Probabilities&#xa;• Explainable AI Human-Readable Action Directives &amp; Security Breakdown&#xa;• Executive Dark Navy Dated PDF Dossiers with Confidential Watermarks" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#f1f5f9;strokeColor=#475569;strokeWidth=2;fontSize=13;fontFamily=Times New Roman;fontColor=#0f172a;align=center;verticalAlign=middle;fontStyle=1;" vertex="1" parent="1">
          <mxGeometry x="250" y="580" width="660" height="90" as="geometry" />
        </mxCell>

        <!-- Connecting Arrows -->
        <mxCell id="e1" style="edgeStyle=orthogonalEdgeStyle;rounded=0;orthogonalLoop=1;jettySize=auto;html=1;strokeColor=#0284c7;strokeWidth=2;" edge="1" parent="1" source="t1" target="t2">
          <mxGeometry relative="1" as="geometry" />
        </mxCell>
        <mxCell id="e2" style="edgeStyle=orthogonalEdgeStyle;rounded=0;orthogonalLoop=1;jettySize=auto;html=1;strokeColor=#7c3aed;strokeWidth=2;" edge="1" parent="1" source="t2" target="t3">
          <mxGeometry relative="1" as="geometry" />
        </mxCell>
        <mxCell id="e3" style="edgeStyle=orthogonalEdgeStyle;rounded=1;orthogonalLoop=1;jettySize=auto;html=1;strokeColor=#d97706;strokeWidth=2;entryX=0.85;entryY=0;entryDx=0;entryDy=0;" edge="1" parent="1" source="t3" target="t4">
          <mxGeometry relative="1" as="geometry">
            <Array as="points">
              <mxPoint x="975" y="310" />
              <mxPoint x="465" y="310" />
            </Array>
          </mxGeometry>
        </mxCell>
        <mxCell id="e4" style="edgeStyle=orthogonalEdgeStyle;rounded=0;orthogonalLoop=1;jettySize=auto;html=1;strokeColor=#16a34a;strokeWidth=2;" edge="1" parent="1" source="t4" target="t5">
          <mxGeometry relative="1" as="geometry" />
        </mxCell>
        <mxCell id="e5" style="edgeStyle=orthogonalEdgeStyle;rounded=0;orthogonalLoop=1;jettySize=auto;html=1;strokeColor=#e11d48;strokeWidth=2;entryX=0.5;entryY=0;entryDx=0;entryDy=0;" edge="1" parent="1" source="t5" target="out">
          <mxGeometry relative="1" as="geometry" />
        </mxCell>

      </root>
    </mxGraphModel>
  </diagram>
</mxfile>"""
    drawio_path = os.path.abspath(os.path.join(os.path.dirname(__file__), "../Architecture_Diagram.drawio"))
    with open(drawio_path, "w", encoding="utf-8") as f:
        f.write(xml_content)
    print(f"Draw.io diagram file generated: {drawio_path}")
    return drawio_path

def update_presentation_with_diagram(img_path):
    """Insert the architecture diagram image directly into Review_1_Presentation.pptx as a dedicated slide."""
    ppt_path = os.path.abspath(os.path.join(os.path.dirname(__file__), "../Review_1_Presentation.pptx"))
    prs = Presentation(ppt_path)
    blank_layout = prs.slide_layouts[6]
    
    # Create new slide right after slide 3 (Outline)
    slide = prs.slides.add_slide(blank_layout)
    
    # Header
    title_box = slide.shapes.add_textbox(Inches(0.8), Inches(0.4), Inches(11.7), Inches(0.8))
    tf = title_box.text_frame
    p = tf.paragraphs[0]
    p.text = "System Architecture Diagram"
    p.font.name = 'Times New Roman'
    p.font.size = Pt(36)
    p.font.bold = True
    p.font.color.rgb = RGBColor(30, 58, 138)
    
    # Divider line
    line = slide.shapes.add_shape(
        MSO_SHAPE.RECTANGLE, Inches(0.8), Inches(1.25), Inches(11.7), Inches(0.02)
    )
    line.fill.solid(); line.fill.fore_color.rgb = RGBColor(203, 213, 225)
    line.line.color.rgb = RGBColor(203, 213, 225)
    
    # Insert high-res Architecture Diagram image
    slide.shapes.add_picture(img_path, Inches(0.8), Inches(1.4), width=Inches(11.7), height=Inches(5.6))
    
    prs.save(ppt_path)
    print(f"Updated PowerPoint presentation with Architecture Diagram: {ppt_path}")

if __name__ == "__main__":
    img = generate_architecture_image()
    drawio = generate_drawio_xml()
    update_presentation_with_diagram(img)
