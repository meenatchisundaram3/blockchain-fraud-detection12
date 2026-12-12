import os
import shutil
import matplotlib.pyplot as plt
import matplotlib.patches as patches

def generate_user_pov_slide_style_diagram(output_png_path):
    """
    Generate User Point of View Architecture diagram matching the EXACT visual styling,
    colors, block hierarchy, and 16:9 aspect ratio of Slide 10 and Slide 15.
    """
    # 16:9 widescreen presentation figure (13.333 x 7.5 inches)
    fig, ax = plt.subplots(figsize=(13.333, 7.5), dpi=300)
    ax.set_xlim(0, 13.333)
    ax.set_ylim(0, 7.5)
    ax.axis('off')
    
    bg_color = '#f8fafc' # Clean slide slate-white background
    fig.patch.set_facecolor(bg_color)
    ax.set_facecolor(bg_color)

    # -------------------------------------------------------------
    # SLIDE HEADER (Matching Slide 10 & 15 typography)
    # -------------------------------------------------------------
    ax.text(0.8, 6.8, "User Point of View Architecture", 
            fontsize=24, fontweight='bold', fontfamily='serif', color='#0f172a', ha='left', va='top')
    ax.text(0.8, 6.35, "AEGIS AI: End-to-End User Experience, Transparent Risk Reasoning & Real-Time Protection Flow", 
            fontsize=11.5, fontfamily='DejaVu Sans', color='#475569', ha='left', va='top')

    # Draw rounded node helper matching Teacher Template style
    def draw_node(x, y, w, h, bg, border, title, subtext=None, title_color='#ffffff', is_dotted=False, border_color=None):
        ls = '--' if is_dotted else '-'
        lw = 2.0 if is_dotted else 1.5
        b_color = border_color if border_color else border
        rect = patches.FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.1,rounding_size=0.12",
                                      facecolor=bg, edgecolor=b_color, linewidth=lw, linestyle=ls)
        ax.add_patch(rect)
        if subtext:
            ax.text(x + w/2, y + h/2 + 0.22, title, ha='center', va='center',
                    fontsize=9.8, fontweight='bold', fontfamily='DejaVu Sans', color=title_color)
            ax.text(x + w/2, y + h/2 - 0.22, subtext, ha='center', va='center',
                    fontsize=8.2, fontfamily='DejaVu Sans', color=title_color)
        else:
            ax.text(x + w/2, y + h/2, title, ha='center', va='center',
                    fontsize=9.8, fontweight='bold', fontfamily='DejaVu Sans', color=title_color)

    # -------------------------------------------------------------
    # 1. Block 1: User Entry / Token Input (Dark Teal)
    # -------------------------------------------------------------
    draw_node(0.8, 2.7, 2.1, 1.7, '#0f766e', '#115e59', 
              "User Input &\nNetwork Selection", 
              "(Paste 0x Token Address\nETH, BSC, Polygon, Arb, Base)")

    # -------------------------------------------------------------
    # 2. Block 2: Interactive Cyber Portal (Deep Blue)
    # -------------------------------------------------------------
    draw_node(3.2, 2.7, 2.2, 1.7, '#1e3a8a', '#172554', 
              "Interactive User\nDashboard Portal", 
              "(React 18 Cyber UI &\nInstant RPC Verification)")

    # -------------------------------------------------------------
    # 3. Middle 3 Stacked Blocks: Core User Experience (Orange/Amber)
    # -------------------------------------------------------------
    # Top: Threat Scoreboard
    draw_node(5.7, 4.35, 2.3, 1.15, '#d97706', '#b45309', 
              "Live Threat Scoreboard", 
              "(0–100 Score: Safe / Suspicious / Trap)")

    # Middle: Explainable AI
    draw_node(5.7, 2.95, 2.3, 1.15, '#d97706', '#b45309', 
              "Explainable AI (XAI) Panel", 
              "(Plain-English Risk Reasons & Taxes)")

    # Bottom: Watchlist Heuristics
    draw_node(5.7, 1.55, 2.3, 1.15, '#d97706', '#b45309', 
              "Wallet & Contract Heuristics", 
              "(Liquidity Lock, Dev & Whale Checks)")

    # -------------------------------------------------------------
    # 4. Block 4: Actionable Output (Dark Navy)
    # -------------------------------------------------------------
    draw_node(8.3, 2.7, 2.1, 1.7, '#0f172a', '#020617', 
              "Pre-Trade Safety Verdict\n& PDF Dossier Export", 
              "(Clear Buy/Avoid Decision &\nFormal Audit Report Download)")

    # -------------------------------------------------------------
    # 5. Block 5: NEW Review-II Proposed Extension (Pink/Red Dotted Box)
    # -------------------------------------------------------------
    bx = 10.7
    by = 2.4
    bw = 1.9
    bh = 2.3
    rect5 = patches.FancyBboxPatch((bx, by), bw, bh, boxstyle="round,pad=0.1,rounding_size=0.12",
                                  facecolor='#fff1f2', edgecolor='#e11d48', linewidth=2.0, linestyle='--')
    ax.add_patch(rect5)
    
    # Internal text for Block 5
    ax.text(bx + bw/2, by + bh - 0.42, "NEW: PHASE-II MODULE", ha='center', va='center',
            fontsize=9.5, fontweight='bold', fontfamily='DejaVu Sans', color='#be123c')
    ax.text(bx + bw/2, by + bh - 0.80, "(Live Mempool Guard)", ha='center', va='center',
            fontsize=8.2, fontstyle='italic', fontfamily='DejaVu Sans', color='#be123c')
    
    b5_bullets = "• Zero-Day Tx Listener\n• Intercepts Pending Rug Pulls\n• Live WebSocket Push Alert"
    ax.text(bx + bw/2, by + 0.65, b5_bullets, ha='center', va='center',
            fontsize=8.2, fontfamily='DejaVu Sans', color='#be123c', linespacing=1.4)

    # Badge: NEW
    ax.text(bx + bw/2, by + bh + 0.28, "NEW", ha='center', va='center', 
            fontsize=11.5, fontweight='bold', fontfamily='DejaVu Sans', color='#e11d48')

    # -------------------------------------------------------------
    # ARROWS
    # -------------------------------------------------------------
    arrow_style = dict(arrowstyle="->,head_length=0.32,head_width=0.20", color="#1e293b", lw=1.6)
    red_arrow_style = dict(arrowstyle="->,head_length=0.35,head_width=0.22", color="#e11d48", lw=2.0, linestyle='--')

    # Block 1 -> Block 2
    ax.annotate("", xy=(3.15, 3.55), xytext=(2.95, 3.55), arrowprops=arrow_style)

    # Block 2 -> 3 Stacked Blocks
    ax.annotate("", xy=(5.65, 4.9), xytext=(5.45, 3.75), arrowprops=arrow_style)
    ax.annotate("", xy=(5.65, 3.55), xytext=(5.45, 3.55), arrowprops=arrow_style)
    ax.annotate("", xy=(5.65, 2.15), xytext=(5.45, 3.35), arrowprops=arrow_style)

    # 3 Stacked Blocks -> Block 4
    ax.annotate("", xy=(8.25, 3.75), xytext=(8.05, 4.9), arrowprops=arrow_style)
    ax.annotate("", xy=(8.25, 3.55), xytext=(8.05, 3.55), arrowprops=arrow_style)
    ax.annotate("", xy=(8.25, 3.35), xytext=(8.05, 2.15), arrowprops=arrow_style)

    # Block 4 -> Block 5 (Red Dotted Arrow)
    ax.annotate("", xy=(10.65, 3.55), xytext=(10.45, 3.55), arrowprops=red_arrow_style)

    # -------------------------------------------------------------
    # Bottom Legend / Summary Box (Mint Green Dashed Box)
    # -------------------------------------------------------------
    container = patches.FancyBboxPatch((0.8, 0.45), 11.8, 0.85, boxstyle="round,pad=0.08,rounding_size=0.08",
                                       facecolor='#ecfdf5', edgecolor='#10b981', linewidth=1.4, linestyle='--')
    ax.add_patch(container)
    
    ax.text(6.7, 0.95, "User Journey (Phase-I): Paste Token Address ➔ Instant Multi-Chain RPC Scan ➔ Explainable Threat Score ➔ Safe Trading Decision & PDF", 
            ha='center', va='center', fontsize=9.2, fontfamily='DejaVu Sans', color='#065f46')
    ax.text(6.7, 0.65, "Phase-II Real-Time Protection (Red Dotted): WebSocket alerts user BEFORE a scammer's pending liquidity pull confirms on-chain", 
            ha='center', va='center', fontsize=9.0, fontweight='bold', fontfamily='DejaVu Sans', color='#be123c')

    plt.tight_layout()
    plt.savefig(output_png_path, dpi=300, bbox_inches='tight', facecolor=fig.get_facecolor(), edgecolor='none')
    plt.close()
    print(f"Generated clean slide-style User POV Architecture PNG: {output_png_path}")

def generate_user_pov_slide_style_drawio_xml(output_drawio_path):
    """
    Generate authentic Draw.io XML for User Point of View Architecture
    matching the exact slide layout: Block 1 -> Block 2 -> 3 Stacked Blocks -> Block 4 -> Block 5 (Red Dotted).
    """
    xml = """<mxfile host="app.diagrams.net" modified="2026-09-17T21:00:00.000Z" agent="Mozilla/5.0" version="21.0.0" type="device">
  <diagram id="AegisAI_UserPOV_SlideStyle" name="User Point of View Architecture">
    <mxGraphModel dx="1200" dy="700" grid="1" gridSize="10" guides="1" tooltips="1" connect="1" arrows="1" fold="1" page="1" pageScale="1" pageWidth="1333" pageHeight="750" background="#f8fafc" math="0" shadow="0">
      <root>
        <mxCell id="0" />
        <mxCell id="1" parent="0" />

        <!-- Header Title -->
        <mxCell id="title" value="User Point of View Architecture" style="text;html=1;strokeColor=none;fillColor=none;align=left;verticalAlign=middle;whiteSpace=wrap;rounded=0;fontSize=26;fontFamily=Georgia;fontStyle=1;fontColor=#0f172a;" vertex="1" parent="1">
          <mxGeometry x="80" y="30" width="700" height="40" as="geometry" />
        </mxCell>
        <mxCell id="subtitle" value="AEGIS AI: End-to-End User Experience, Transparent Risk Reasoning &amp; Real-Time Protection Flow" style="text;html=1;strokeColor=none;fillColor=none;align=left;verticalAlign=middle;whiteSpace=wrap;rounded=0;fontSize=13;fontFamily=Helvetica;fontColor=#475569;" vertex="1" parent="1">
          <mxGeometry x="80" y="70" width="800" height="25" as="geometry" />
        </mxCell>

        <!-- Block 1: User Input & Network Selection (Teal) -->
        <mxCell id="b1" value="User Input &amp;&#xa;Network Selection&#xa;&#xa;(Paste 0x Token Address&#xa;ETH, BSC, Polygon, Arb, Base)" style="rounded=1;arcSize=12;whiteSpace=wrap;html=1;fillColor=#0f766e;strokeColor=#115e59;strokeWidth=2;fontSize=13;fontFamily=Helvetica;fontColor=#ffffff;fontStyle=1;align=center;verticalAlign=middle;" vertex="1" parent="1">
          <mxGeometry x="80" y="240" width="210" height="170" as="geometry" />
        </mxCell>

        <!-- Block 2: Interactive User Dashboard Portal (Blue) -->
        <mxCell id="b2" value="Interactive User&#xa;Dashboard Portal&#xa;&#xa;(React 18 Cyber UI &amp;&#xa;Instant RPC Verification)" style="rounded=1;arcSize=12;whiteSpace=wrap;html=1;fillColor=#1e3a8a;strokeColor=#172554;strokeWidth=2;fontSize=13;fontFamily=Helvetica;fontColor=#ffffff;fontStyle=1;align=center;verticalAlign=middle;" vertex="1" parent="1">
          <mxGeometry x="320" y="240" width="220" height="170" as="geometry" />
        </mxCell>

        <!-- Block 3a: Live Threat Scoreboard (Orange Top) -->
        <mxCell id="b3a" value="Live Threat Scoreboard&#xa;&#xa;(0–100 Score: Safe / Suspicious / Trap)" style="rounded=1;arcSize=12;whiteSpace=wrap;html=1;fillColor=#d97706;strokeColor=#b45309;strokeWidth=2;fontSize=12;fontFamily=Helvetica;fontColor=#ffffff;fontStyle=1;align=center;verticalAlign=middle;" vertex="1" parent="1">
          <mxGeometry x="570" y="90" width="230" height="115" as="geometry" />
        </mxCell>

        <!-- Block 3b: Explainable AI Panel (Orange Middle) -->
        <mxCell id="b3b" value="Explainable AI (XAI) Panel&#xa;&#xa;(Plain-English Risk Reasons &amp; Taxes)" style="rounded=1;arcSize=12;whiteSpace=wrap;html=1;fillColor=#d97706;strokeColor=#b45309;strokeWidth=2;fontSize=12;fontFamily=Helvetica;fontColor=#ffffff;fontStyle=1;align=center;verticalAlign=middle;" vertex="1" parent="1">
          <mxGeometry x="570" y="240" width="230" height="115" as="geometry" />
        </mxCell>

        <!-- Block 3c: Watchlist & Heuristics (Orange Bottom) -->
        <mxCell id="b3c" value="Wallet &amp; Contract Heuristics&#xa;&#xa;(Liquidity Lock, Dev &amp; Whale Checks)" style="rounded=1;arcSize=12;whiteSpace=wrap;html=1;fillColor=#d97706;strokeColor=#b45309;strokeWidth=2;fontSize=12;fontFamily=Helvetica;fontColor=#ffffff;fontStyle=1;align=center;verticalAlign=middle;" vertex="1" parent="1">
          <mxGeometry x="570" y="390" width="230" height="115" as="geometry" />
        </mxCell>

        <!-- Block 4: Actionable Decision & PDF Dossier (Dark Navy) -->
        <mxCell id="b4" value="Pre-Trade Safety Verdict&#xa;&amp; PDF Dossier Export&#xa;&#xa;(Clear Buy/Avoid Decision &amp;&#xa;Formal Audit Report Download)" style="rounded=1;arcSize=12;whiteSpace=wrap;html=1;fillColor=#0f172a;strokeColor=#020617;strokeWidth=2;fontSize=13;fontFamily=Helvetica;fontColor=#ffffff;fontStyle=1;align=center;verticalAlign=middle;" vertex="1" parent="1">
          <mxGeometry x="830" y="240" width="210" height="170" as="geometry" />
        </mxCell>

        <!-- Block 5: NEW Review-II Mempool Guard (Pink/Red Dashed) -->
        <mxCell id="b5" value="NEW: PHASE-II MODULE&#xa;(Live Mempool Guard)&#xa;&#xa;• Zero-Day Tx Listener&#xa;• Intercepts Pending Rug Pulls&#xa;• Live WebSocket Push Alert" style="rounded=1;arcSize=12;whiteSpace=wrap;html=1;fillColor=#fff1f2;strokeColor=#e11d48;strokeWidth=2.5;strokeDashed=1;fontSize=11.5;fontFamily=Helvetica;fontColor=#be123c;fontStyle=1;align=center;verticalAlign=middle;spacing=4;" vertex="1" parent="1">
          <mxGeometry x="1070" y="210" width="190" height="230" as="geometry" />
        </mxCell>

        <!-- NEW Badge above Block 5 -->
        <mxCell id="badge_new" value="NEW" style="text;html=1;strokeColor=none;fillColor=none;align=center;verticalAlign=middle;whiteSpace=wrap;rounded=0;fontSize=14;fontFamily=Helvetica;fontStyle=1;fontColor=#e11d48;" vertex="1" parent="1">
          <mxGeometry x="1135" y="175" width="60" height="25" as="geometry" />
        </mxCell>

        <!-- Bottom Legend Box (Mint Green Dashed) -->
        <mxCell id="legend" value="User Journey (Phase-I): Paste Token Address ➔ Instant Multi-Chain RPC Scan ➔ Explainable Threat Score ➔ Safe Trading Decision &amp; PDF&#xa;Phase-II Real-Time Protection (Red Dotted): WebSocket alerts user BEFORE a scammer's pending liquidity pull confirms on-chain" style="rounded=1;arcSize=8;whiteSpace=wrap;html=1;fillColor=#ecfdf5;strokeColor=#10b981;strokeWidth=1.5;strokeDashed=1;fontSize=12;fontFamily=Helvetica;fontColor=#065f46;fontStyle=1;align=center;verticalAlign=middle;spacing=8;" vertex="1" parent="1">
          <mxGeometry x="80" y="550" width="1180" height="85" as="geometry" />
        </mxCell>

        <!-- CONNECTING ARROWS -->
        <!-- b1 -> b2 -->
        <mxCell id="a1" style="edgeStyle=orthogonalEdgeStyle;rounded=0;orthogonalLoop=1;jettySize=auto;html=1;strokeColor=#1e293b;strokeWidth=2;" edge="1" parent="1" source="b1" target="b2">
          <mxGeometry relative="1" as="geometry" />
        </mxCell>

        <!-- b2 -> b3a (Top) -->
        <mxCell id="a2_top" style="edgeStyle=orthogonalEdgeStyle;rounded=0;orthogonalLoop=1;jettySize=auto;html=1;strokeColor=#1e293b;strokeWidth=2;entryX=0;entryY=0.5;entryDx=0;entryDy=0;" edge="1" parent="1" source="b2" target="b3a">
          <mxGeometry relative="1" as="geometry">
            <Array as="points">
              <mxPoint x="555" y="325" />
              <mxPoint x="555" y="148" />
            </Array>
          </mxGeometry>
        </mxCell>

        <!-- b2 -> b3b (Middle) -->
        <mxCell id="a2_mid" style="edgeStyle=orthogonalEdgeStyle;rounded=0;orthogonalLoop=1;jettySize=auto;html=1;strokeColor=#1e293b;strokeWidth=2;" edge="1" parent="1" source="b2" target="b3b">
          <mxGeometry relative="1" as="geometry" />
        </mxCell>

        <!-- b2 -> b3c (Bottom) -->
        <mxCell id="a2_bot" style="edgeStyle=orthogonalEdgeStyle;rounded=0;orthogonalLoop=1;jettySize=auto;html=1;strokeColor=#1e293b;strokeWidth=2;entryX=0;entryY=0.5;entryDx=0;entryDy=0;" edge="1" parent="1" source="b2" target="b3c">
          <mxGeometry relative="1" as="geometry">
            <Array as="points">
              <mxPoint x="555" y="325" />
              <mxPoint x="555" y="448" />
            </Array>
          </mxGeometry>
        </mxCell>

        <!-- b3a -> b4 -->
        <mxCell id="a3_top" style="edgeStyle=orthogonalEdgeStyle;rounded=0;orthogonalLoop=1;jettySize=auto;html=1;strokeColor=#1e293b;strokeWidth=2;exitX=1;exitY=0.5;exitDx=0;exitDy=0;entryX=0;entryY=0.35;entryDx=0;entryDy=0;" edge="1" parent="1" source="b3a" target="b4">
          <mxGeometry relative="1" as="geometry">
            <Array as="points">
              <mxPoint x="815" y="148" />
              <mxPoint x="815" y="300" />
            </Array>
          </mxGeometry>
        </mxCell>

        <!-- b3b -> b4 -->
        <mxCell id="a3_mid" style="edgeStyle=orthogonalEdgeStyle;rounded=0;orthogonalLoop=1;jettySize=auto;html=1;strokeColor=#1e293b;strokeWidth=2;" edge="1" parent="1" source="b3b" target="b4">
          <mxGeometry relative="1" as="geometry" />
        </mxCell>

        <!-- b3c -> b4 -->
        <mxCell id="a3_bot" style="edgeStyle=orthogonalEdgeStyle;rounded=0;orthogonalLoop=1;jettySize=auto;html=1;strokeColor=#1e293b;strokeWidth=2;exitX=1;exitY=0.5;exitDx=0;exitDy=0;entryX=0;entryY=0.65;entryDx=0;entryDy=0;" edge="1" parent="1" source="b3c" target="b4">
          <mxGeometry relative="1" as="geometry">
            <Array as="points">
              <mxPoint x="815" y="448" />
              <mxPoint x="815" y="350" />
            </Array>
          </mxGeometry>
        </mxCell>

        <!-- b4 -> b5 (Red Dotted Arrow) -->
        <mxCell id="a4_red" style="edgeStyle=orthogonalEdgeStyle;rounded=0;orthogonalLoop=1;jettySize=auto;html=1;strokeColor=#e11d48;strokeWidth=2.5;strokeDashed=1;" edge="1" parent="1" source="b4" target="b5">
          <mxGeometry relative="1" as="geometry" />
        </mxCell>

      </root>
    </mxGraphModel>
  </diagram>
</mxfile>"""
    with open(output_drawio_path, "w", encoding="utf-8") as f:
        f.write(xml)
    print(f"Generated clean slide-style User POV Draw.io XML: {output_drawio_path}")

if __name__ == "__main__":
    base_dir = r"d:\finalyear project"
    png_out = os.path.join(base_dir, "User_Point_of_View_Architecture.png")
    drawio_out = os.path.join(base_dir, "User_Point_of_View_Architecture.drawio")
    
    generate_user_pov_slide_style_diagram(png_out)
    generate_user_pov_slide_style_drawio_xml(drawio_out)
    
    # Also overwrite the other copy so both files are identical
    shutil.copy(png_out, os.path.join(base_dir, "Architecture_Diagram_User_POV.png"))
    shutil.copy(drawio_out, os.path.join(base_dir, "Architecture_Diagram_User_POV.drawio"))
    print("ALL CLEAN SLIDE-STYLE ASSETS UPDATED SUCCESSFULLY!")
