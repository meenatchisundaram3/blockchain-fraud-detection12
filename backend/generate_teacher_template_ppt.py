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

def generate_base_paper_methodology_img():
    """Generate Base Paper Methodology Block Diagram matching Teacher's Slide 10 style."""
    fig, ax = plt.subplots(figsize=(12, 6), dpi=300)
    ax.set_xlim(0, 12)
    ax.set_ylim(0, 6)
    ax.axis('off')
    fig.patch.set_facecolor('#f8fafc')
    ax.set_facecolor('#f8fafc')

    # Draw rounded box helper
    def draw_node(x, y, w, h, bg, border, title, subtext=None, title_color='#ffffff'):
        rect = patches.FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.1,rounding_size=0.1",
                                      facecolor=bg, edgecolor=border, linewidth=1.5)
        ax.add_patch(rect)
        if subtext:
            ax.text(x + w/2, y + h/2 + 0.18, title, ha='center', va='center',
                    fontsize=10, fontweight='bold', fontfamily='DejaVu Sans', color=title_color)
            ax.text(x + w/2, y + h/2 - 0.18, subtext, ha='center', va='center',
                    fontsize=8.5, fontfamily='DejaVu Sans', color=title_color)
        else:
            ax.text(x + w/2, y + h/2, title, ha='center', va='center',
                    fontsize=10, fontweight='bold', fontfamily='DejaVu Sans', color=title_color)

    # Base Paper Nodes
    # Left Input
    draw_node(0.5, 2.2, 2.4, 1.6, '#0f766e', '#115e59', "DeFi Smart Contract\nBytecode & Source", "(12,480 Etherscan contracts)")
    
    # Preprocessing / Disassembly
    draw_node(3.4, 2.2, 2.6, 1.6, '#1e3a8a', '#172554', "EVM Disassembly &\nCFG Construction", "(Basic blocks & Opcode graph)")
    
    # 3 Parallel Checks
    draw_node(6.5, 3.8, 2.4, 1.1, '#d97706', '#b45309', "Privileged Modifier Check", "(onlyOwner overrides)")
    draw_node(6.5, 2.45, 2.4, 1.1, '#d97706', '#b45309', "Symbolic Path Analysis", "(transfer & withdraw flows)")
    draw_node(6.5, 1.1, 2.4, 1.1, '#d97706', '#b45309', "Pattern Rule Matching", "(Mint/Burn/Blacklist traps)")

    # Output
    draw_node(9.4, 2.2, 2.2, 1.6, '#0f172a', '#020617', "Binary Hazard Output", "(Malicious vs. Benign)")

    # Arrows
    arrow_style = dict(arrowstyle="->,head_length=0.35,head_width=0.2", color="#1e293b", lw=1.5)
    ax.annotate("", xy=(3.35, 3.0), xytext=(2.95, 3.0), arrowprops=arrow_style)
    
    # Split to 3
    ax.annotate("", xy=(6.45, 4.35), xytext=(6.05, 3.2), arrowprops=arrow_style)
    ax.annotate("", xy=(6.45, 3.0), xytext=(6.05, 3.0), arrowprops=arrow_style)
    ax.annotate("", xy=(6.45, 1.65), xytext=(6.05, 2.8), arrowprops=arrow_style)

    # Merge to Output
    ax.annotate("", xy=(9.35, 3.2), xytext=(8.95, 4.35), arrowprops=arrow_style)
    ax.annotate("", xy=(9.35, 3.0), xytext=(8.95, 3.0), arrowprops=arrow_style)
    ax.annotate("", xy=(9.35, 2.8), xytext=(8.95, 1.65), arrowprops=arrow_style)

    # Bottom Container Box for Symbolic Verification Layer
    container = patches.FancyBboxPatch((0.5, 0.2), 11.1, 0.65, boxstyle="round,pad=0.08,rounding_size=0.08",
                                       facecolor='#ecfdf5', edgecolor='#10b981', linewidth=1.2, linestyle='--')
    ax.add_patch(container)
    ax.text(6.0, 0.52, "Static Symbolic Verification Layer (Chen et al., IEEE TSE 2024)", 
            ha='center', va='center', fontsize=9.5, fontweight='bold', fontfamily='DejaVu Sans', color='#065f46')

    plt.tight_layout()
    img_path = os.path.abspath(os.path.join(os.path.dirname(__file__), "../Base_Paper_Methodology.png"))
    plt.savefig(img_path, dpi=300, bbox_inches='tight', facecolor=fig.get_facecolor(), edgecolor='none')
    plt.close()
    return img_path

def generate_review2_modified_block_diagram():
    """Generate Proposed Phase-II Modified Block Diagram with RED DOTTED additions matching Teacher's Slide 15 style."""
    fig, ax = plt.subplots(figsize=(12, 6), dpi=300)
    ax.set_xlim(0, 12)
    ax.set_ylim(0, 6)
    ax.axis('off')
    fig.patch.set_facecolor('#f8fafc')
    ax.set_facecolor('#f8fafc')

    # Draw rounded box helper
    def draw_node(x, y, w, h, bg, border, title, subtext=None, title_color='#ffffff', is_dotted=False, border_color=None):
        ls = '--' if is_dotted else '-'
        lw = 2.0 if is_dotted else 1.5
        b_color = border_color if border_color else border
        rect = patches.FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.1,rounding_size=0.1",
                                      facecolor=bg, edgecolor=b_color, linewidth=lw, linestyle=ls)
        ax.add_patch(rect)
        if subtext:
            ax.text(x + w/2, y + h/2 + 0.18, title, ha='center', va='center',
                    fontsize=9.5, fontweight='bold', fontfamily='DejaVu Sans', color=title_color)
            ax.text(x + w/2, y + h/2 - 0.18, subtext, ha='center', va='center',
                    fontsize=8.0, fontfamily='DejaVu Sans', color=title_color)
        else:
            ax.text(x + w/2, y + h/2, title, ha='center', va='center',
                    fontsize=9.5, fontweight='bold', fontfamily='DejaVu Sans', color=title_color)

    # Base Flow (Solid)
    draw_node(0.4, 2.3, 2.0, 1.5, '#0f766e', '#115e59', "On-Chain Token Data\n& Bytecode (RPC)", "(Multi-Chain EVM)")
    draw_node(2.7, 2.3, 2.2, 1.5, '#1e3a8a', '#172554', "13-Feature Extraction\n& Normalization", "(Liquidity, Dev %, Whale)")
    
    # 3 Parallel Core Tasks
    draw_node(5.2, 3.8, 2.2, 1.0, '#d97706', '#b45309', "Random Forest Model", "(Fraud Risk Scoring)")
    draw_node(5.2, 2.55, 2.2, 1.0, '#d97706', '#b45309', "XAI Attribution", "(Feature explanations)")
    draw_node(5.2, 1.3, 2.2, 1.0, '#d97706', '#b45309', "Wallet Heuristics", "(Mixer & Drain checks)")

    # Base Decision Output
    draw_node(7.7, 2.3, 1.8, 1.5, '#0f172a', '#020617', "Integrated Auditor\nDashboard Output", "(0-100 Score & PDF)")

    # NEW Phase-II Additions (RED DOTTED BOX)
    draw_node(9.8, 2.0, 1.9, 2.1, '#fff1f2', '#e11d48', "NEW: PHASE-II MODULE\n\n• Mempool Zero-Day\n  Tx Listener\n• Automated EVM\n  Bytecode Decompiler", "(Pending Liquidity Pulls)", title_color='#be123c', is_dotted=True, border_color='#e11d48')
    
    # Badge: NEW
    ax.text(10.75, 4.3, "NEW", ha='center', va='center', fontsize=11, fontweight='bold', fontfamily='DejaVu Sans', color='#e11d48')

    # Arrows
    arrow_style = dict(arrowstyle="->,head_length=0.3,head_width=0.18", color="#1e293b", lw=1.5)
    red_arrow_style = dict(arrowstyle="->,head_length=0.35,head_width=0.2", color="#e11d48", lw=2.0, linestyle='--')
    
    ax.annotate("", xy=(2.65, 3.05), xytext=(2.45, 3.05), arrowprops=arrow_style)
    ax.annotate("", xy=(5.15, 4.3), xytext=(4.95, 3.2), arrowprops=arrow_style)
    ax.annotate("", xy=(5.15, 3.05), xytext=(4.95, 3.05), arrowprops=arrow_style)
    ax.annotate("", xy=(5.15, 1.8), xytext=(4.95, 2.9), arrowprops=arrow_style)

    ax.annotate("", xy=(7.65, 3.2), xytext=(7.45, 4.3), arrowprops=arrow_style)
    ax.annotate("", xy=(7.65, 3.05), xytext=(7.45, 3.05), arrowprops=arrow_style)
    ax.annotate("", xy=(7.65, 2.9), xytext=(7.45, 1.8), arrowprops=arrow_style)

    # Connect Output to Phase-II Module (Red Dotted Arrow)
    ax.annotate("", xy=(9.75, 3.05), xytext=(9.55, 3.05), arrowprops=red_arrow_style)

    # Bottom Legend / Interpretability Box
    container = patches.FancyBboxPatch((0.4, 0.2), 11.3, 0.8, boxstyle="round,pad=0.08,rounding_size=0.08",
                                       facecolor='#ecfdf5', edgecolor='#10b981', linewidth=1.2, linestyle='--')
    ax.add_patch(container)
    ax.text(6.0, 0.7, "Original (Phase-I): 13-Feature Extraction + Random Forest Classifier (96.45% F1) + Multi-Chain RPC", 
            ha='center', va='center', fontsize=9.0, fontfamily='DejaVu Sans', color='#065f46')
    ax.text(6.0, 0.4, "Phase-II Addition (Red Dotted): Real-time Mempool WebSocket interception of pending liquidity pull transactions", 
            ha='center', va='center', fontsize=9.0, fontweight='bold', fontfamily='DejaVu Sans', color='#be123c')

    plt.tight_layout()
    img_path = os.path.abspath(os.path.join(os.path.dirname(__file__), "../Review2_Modified_Block_Diagram.png"))
    plt.savefig(img_path, dpi=300, bbox_inches='tight', facecolor=fig.get_facecolor(), edgecolor='none')
    plt.close()
    return img_path

def build_teacher_compliant_ppt():
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    blank_layout = prs.slide_layouts[6]

    # Colors
    NAVY = RGBColor(15, 23, 42)
    BLUE = RGBColor(30, 58, 138)
    DARK_GRAY = RGBColor(51, 65, 85)
    LIGHT_BG = RGBColor(248, 250, 252)
    BORDER_COLOR = RGBColor(203, 213, 225)
    WHITE = RGBColor(255, 255, 255)
    TABLE_HEADER_BG = RGBColor(30, 58, 138)
    TABLE_ROW_ALT = RGBColor(241, 245, 249)
    RED_ACCENT = RGBColor(225, 29, 72)
    GREEN_ACCENT = RGBColor(16, 185, 129)

    TOTAL_SLIDES = 21

    def add_header(slide, title_text, slide_num=None, category_sub=None):
        if category_sub:
            sub_box = slide.shapes.add_textbox(Inches(0.8), Inches(0.2), Inches(11.7), Inches(0.3))
            stf = sub_box.text_frame
            sp = stf.paragraphs[0]
            sp.text = category_sub.upper()
            sp.font.name = 'Times New Roman'
            sp.font.size = Pt(11)
            sp.font.bold = True
            sp.font.color.rgb = RGBColor(148, 163, 184)

        title_box = slide.shapes.add_textbox(Inches(0.8), Inches(0.4), Inches(11.7), Inches(0.85))
        tf = title_box.text_frame
        tf.word_wrap = True
        tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = 0
        p = tf.paragraphs[0]
        p.text = title_text
        p.font.name = 'Times New Roman'
        p.font.size = Pt(36)
        p.font.bold = True
        p.font.color.rgb = BLUE
        
        # Horizontal divider line
        line = slide.shapes.add_shape(
            MSO_SHAPE.RECTANGLE, Inches(0.8), Inches(1.3), Inches(11.7), Inches(0.02)
        )
        line.fill.solid(); line.fill.fore_color.rgb = BORDER_COLOR
        line.line.color.rgb = BORDER_COLOR
        
        # Bottom slide number (Slide N / 21)
        if slide_num:
            num_box = slide.shapes.add_textbox(Inches(11.0), Inches(6.85), Inches(1.8), Inches(0.4))
            np_tf = num_box.text_frame
            np_p = np_tf.paragraphs[0]
            np_p.text = f"{slide_num} / {TOTAL_SLIDES}"
            np_p.font.name = 'Times New Roman'
            np_p.font.size = Pt(13)
            np_p.font.color.rgb = RGBColor(148, 163, 184)
            np_p.alignment = PP_ALIGN.RIGHT

    # ----------------------------------------------------
    # SLIDE 1: Title Slide (Strict IFET Format)
    # ----------------------------------------------------
    s1 = prs.slides.add_slide(blank_layout)
    
    # Border Frame
    border = s1.shapes.add_shape(
        MSO_SHAPE.RECTANGLE, Inches(0.5), Inches(0.4), Inches(12.333), Inches(6.7)
    )
    border.fill.background()
    border.line.color.rgb = BLUE
    border.line.width = Pt(2)

    # College Header
    ch_box = s1.shapes.add_textbox(Inches(1.0), Inches(0.6), Inches(11.333), Inches(1.2))
    chtf = ch_box.text_frame
    chtf.word_wrap = True
    
    cp1 = chtf.paragraphs[0]
    cp1.text = "IFET COLLEGE OF ENGINEERING"
    cp1.font.name = 'Times New Roman'; cp1.font.size = Pt(26); cp1.font.bold = True; cp1.font.color.rgb = BLUE; cp1.alignment = PP_ALIGN.CENTER
    
    cp2 = chtf.add_paragraph()
    cp2.text = "(An Autonomous Institution) — DEPARTMENT OF ARTIFICIAL INTELLIGENCE & DATA SCIENCE"
    cp2.font.name = 'Times New Roman'; cp2.font.size = Pt(14); cp2.font.bold = True; cp2.font.color.rgb = DARK_GRAY; cp2.alignment = PP_ALIGN.CENTER

    # Title & Subtitle Box
    t_box = s1.shapes.add_textbox(Inches(1.0), Inches(2.1), Inches(11.333), Inches(2.6))
    ttf = t_box.text_frame
    ttf.word_wrap = True
    
    tp1 = ttf.paragraphs[0]
    tp1.text = "AEGIS AI"
    tp1.font.name = 'Times New Roman'; tp1.font.size = Pt(44); tp1.font.bold = True; tp1.font.color.rgb = BLUE; tp1.alignment = PP_ALIGN.CENTER
    
    tp2 = ttf.add_paragraph()
    tp2.text = "AI-Based Blockchain Fraud and Rug Pull Detection Platform"
    tp2.font.name = 'Times New Roman'; tp2.font.size = Pt(30); tp2.font.bold = True; tp2.font.color.rgb = NAVY; tp2.alignment = PP_ALIGN.CENTER

    tp3 = ttf.add_paragraph()
    tp3.text = "ACADEMIC YEAR: 2026 – 2027"
    tp3.font.name = 'Times New Roman'; tp3.font.size = Pt(16); tp3.font.bold = True; tp3.font.color.rgb = DARK_GRAY; tp3.alignment = PP_ALIGN.CENTER

    info_box = s1.shapes.add_textbox(Inches(1.5), Inches(4.9), Inches(10.3), Inches(1.8))
    itf = info_box.text_frame; itf.word_wrap = True
    
    ip1 = itf.paragraphs[0]
    ip1.text = "PRESENTED BY:\t\t\t\t\tSUPERVISOR:"
    ip1.font.name = 'Times New Roman'; ip1.font.size = Pt(18); ip1.font.bold = True; ip1.font.color.rgb = BLUE
    
    ip2 = itf.add_paragraph()
    ip2.text = "S. MEENATCHI SUNDARAM\t\t\t\tMrs. R. Shalini,"
    ip2.font.name = 'Times New Roman'; ip2.font.size = Pt(20); ip2.font.bold = True; ip2.font.color.rgb = NAVY

    ip3 = itf.add_paragraph()
    ip3.text = "Reg. No: 421123106029\t\t\t\t\t(AP / AI&DS)"
    ip3.font.name = 'Times New Roman'; ip3.font.size = Pt(18); ip3.font.color.rgb = DARK_GRAY

    # ----------------------------------------------------
    # SLIDE 2: Presentation Outline
    # ----------------------------------------------------
    s2 = prs.slides.add_slide(blank_layout)
    add_header(s2, "Presentation Outline", 2)
    
    outlines = [
        "▪ Introduction (Conical / Funnel Method)",
        "▪ Literature Survey (10 Shortlisted IEEE / Elsevier Base Papers)",
        "▪ Literature Summary & Research Gap Identified",
        "▪ Objectives (Review-I Completed 75% vs. Review-II Proposed 25%)",
        "▪ Base Paper Study — Overview, Methodology, Algorithm, Results & Limitations",
        "▪ Review-I: Work Status & 75% Phase-I Completed Deliverables",
        "▪ Review-I Results (Base Paper Published vs. Student's Phase-I Reproduction)",
        "▪ Proposed Review-II Modification (Modified Block Diagram & Red Dotted Steps)",
        "▪ Expected Improvement & Success Criteria",
        "▪ Conclusion & References"
    ]
    box = s2.shapes.add_textbox(Inches(1.2), Inches(1.5), Inches(10.9), Inches(5.2))
    tf = box.text_frame; tf.word_wrap = True
    for i, item in enumerate(outlines):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.text = item
        p.font.name = 'Times New Roman'; p.font.size = Pt(21)
        p.font.bold = True if ("Review-I" in item or "Review-II" in item or "Base Paper" in item) else False
        p.font.color.rgb = BLUE if ("Review-I" in item or "Review-II" in item or "Base Paper" in item) else DARK_GRAY
        p.space_after = Pt(8)

    # ----------------------------------------------------
    # SLIDE 3: Introduction (Conical / Funnel Method)
    # ----------------------------------------------------
    s3 = prs.slides.add_slide(blank_layout)
    add_header(s3, "Introduction (Conical / Funnel Method)", 3)
    
    funnel_points = [
        ("Broad Field:", "Artificial Intelligence & Decentralized Blockchain Ecosystems."),
        ("Sub-Domain:", "Smart Contract Vulnerability Assessment & Machine Learning DeFi Forensics."),
        ("Problem Area:", "DeFi projects suffer from exit scams, honeypots, and liquidity removal rug pulls ($2.8B annual loss), which static code scanners fail to detect in real-time."),
        ("Project Focus:", "Developing a multi-tier platform combining EVM RPC bytecode verification, 13 on-chain feature vectors, and Explainable AI (XAI) transparent scoring."),
        ("Objective Statement:", "Deliver an autonomous fraud detection system that classifies DeFi contracts into Safe, Suspicious, or Fraudulent with sub-second inference latency.")
    ]
    box = s3.shapes.add_textbox(Inches(1.0), Inches(1.5), Inches(11.3), Inches(5.2))
    tf = box.text_frame; tf.word_wrap = True
    for i, (label, text) in enumerate(funnel_points):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.text = f"▪ {label} {text}"
        p.font.name = 'Times New Roman'; p.font.size = Pt(20); p.font.color.rgb = DARK_GRAY
        p.space_after = Pt(10)

    # ----------------------------------------------------
    # SLIDE 4: Problem Statement & Objectives
    # ----------------------------------------------------
    s4 = prs.slides.add_slide(blank_layout)
    add_header(s4, "Problem Statement & Objectives", 4)
    
    # Problem statement box
    p_box = s4.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(1.0), Inches(1.5), Inches(11.3), Inches(1.3))
    p_box.fill.solid(); p_box.fill.fore_color.rgb = RGBColor(254, 242, 242); p_box.line.color.rgb = RGBColor(248, 113, 113)
    
    ptf = s4.shapes.add_textbox(Inches(1.2), Inches(1.55), Inches(10.9), Inches(1.2)).text_frame
    ptf.word_wrap = True
    pp1 = ptf.paragraphs[0]; pp1.text = "Problem Statement:"; pp1.font.name = 'Times New Roman'; pp1.font.size = Pt(18); pp1.font.bold = True; pp1.font.color.rgb = RGBColor(185, 28, 28)
    pp2 = ptf.add_paragraph()
    pp2.text = "Design an accurate, real-time blockchain fraud detector that identifies smart contract rug pulls and honeypot traps across EVM networks before liquidity is drained, with Explainable AI attribution."
    pp2.font.name = 'Times New Roman'; pp2.font.size = Pt(16); pp2.font.color.rgb = DARK_GRAY

    # Objectives (Completed 75% vs Remaining 25%)
    obj_box = s4.shapes.add_textbox(Inches(1.0), Inches(2.9), Inches(11.3), Inches(3.9))
    otf = obj_box.text_frame; otf.word_wrap = True
    
    objs = [
        ("▪ Review-I Objective (Completed — 75%):", True, BLUE),
        ("  • Extract 13 on-chain feature vectors (liquidity lock %, dev allocation, whale entropy, taxes).", False, DARK_GRAY),
        ("  • Implement multi-chain EVM RPC bytecode validation (eth_getCode) to distinguish contracts from EOAs.", False, DARK_GRAY),
        ("  • Train and reproduce Random Forest champion classifier achieving 96.45% F1-Score on exploit benchmark data.", False, DARK_GRAY),
        ("  • Deploy interactive Cyber UI with Explainable AI (XAI) and ReportLab executive PDF dossier generator.", False, DARK_GRAY),
        ("▪ Review-II Objective (Proposed — Remaining 25%):", True, RED_ACCENT),
        ("  • Integrate real-time WebSocket Mempool transaction listener to intercept pending removeLiquidity() calls.", False, DARK_GRAY),
        ("  • Build automated EVM opcode decompiler for closed-source unverified smart contracts.", False, DARK_GRAY)
    ]
    for i, (text, is_bold, color) in enumerate(objs):
        p = otf.paragraphs[0] if i == 0 else otf.add_paragraph()
        p.text = text
        p.font.name = 'Times New Roman'; p.font.size = Pt(17) if is_bold else Pt(15); p.font.bold = is_bold; p.font.color.rgb = color
        p.space_after = Pt(3)

    # ----------------------------------------------------
    # SLIDE 5: Literature Survey (1 of 2)
    # ----------------------------------------------------
    s5 = prs.slides.add_slide(blank_layout)
    add_header(s5, "Literature Survey (1 of 2)", 5)
    t5 = s5.shapes.add_table(6, 5, Inches(0.8), Inches(1.5), Inches(11.7), Inches(4.9)).table
    t5.columns[0].width = Inches(1.8); t5.columns[1].width = Inches(2.8); t5.columns[2].width = Inches(2.2); t5.columns[3].width = Inches(2.3); t5.columns[4].width = Inches(2.6)

    headers = ["Author(s) / Year", "Title of the paper", "Model / Method", "Key Result", "Limitation"]
    for col_idx, h in enumerate(headers):
        cell = t5.cell(0, col_idx); cell.fill.solid(); cell.fill.fore_color.rgb = TABLE_HEADER_BG
        p = cell.text_frame.paragraphs[0]; p.text = h; p.font.name = 'Times New Roman'; p.font.size = Pt(14); p.font.bold = True; p.font.color.rgb = WHITE; p.alignment = PP_ALIGN.CENTER

    data_p1 = [
        ("Chen et al.\n(IEEE TSE, 2024)", "CRPWarner: Warning Risk of Contract-Related Rug Pulls", "Static Bytecode Analysis + CFG Traversal", "91.8% Precision on malicious functions", "No liquidity lock or wallet behavior tracking"),
        ("Xia et al.\n(Elsevier B&RA, 2025)", "Rug Pull Detection on DEX Using Transaction Data", "Time-window feature extraction + RF", "Early prediction in first 24 hours", "Uniswap V3 specific; ignores contract code"),
        ("Mazorra et al.\n(Elsevier, 2025)", "Detecting Rug Pulls in DEXs: Meme Coins", "Checksum fingerprinting + Gradient Boost", ">98% detection on meme coins", "Checksums easily evaded by code obfuscation"),
        ("Kumar & Sharma\n(IEEE ICKECS, 2024)", "ML for Fraud Detection in Blockchain Transactions", "Random Forest / SVM / Isolation Forest", "98.2% Accuracy on transaction anomalies", "Generic transaction fraud; not DeFi specific"),
        ("Zhang et al.\n(Elsevier SCP, 2024)", "Smart Contract Vulnerability Using Wide & Deep NN", "Wide & Deep Neural Network on Opcodes", "Outperforms static vulnerability detectors", "Targets reentrancy, misses liquidity exit scams")
    ]
    for row_idx, row in enumerate(data_p1):
        for col_idx, text in enumerate(row):
            cell = t5.cell(row_idx + 1, col_idx)
            cell.fill.solid(); cell.fill.fore_color.rgb = WHITE if row_idx % 2 == 0 else TABLE_ROW_ALT
            p = cell.text_frame.paragraphs[0]
            p.text = text
            p.font.name = 'Times New Roman'; p.font.size = Pt(12); p.font.color.rgb = NAVY
            if col_idx == 0: p.font.bold = True

    # ----------------------------------------------------
    # SLIDE 6: Literature Survey (2 of 2)
    # ----------------------------------------------------
    s6 = prs.slides.add_slide(blank_layout)
    add_header(s6, "Literature Survey (2 of 2)", 6)
    t6 = s6.shapes.add_table(6, 5, Inches(0.8), Inches(1.5), Inches(11.7), Inches(4.9)).table
    t6.columns[0].width = Inches(1.8); t6.columns[1].width = Inches(2.8); t6.columns[2].width = Inches(2.2); t6.columns[3].width = Inches(2.3); t6.columns[4].width = Inches(2.6)

    for col_idx, h in enumerate(headers):
        cell = t6.cell(0, col_idx); cell.fill.solid(); cell.fill.fore_color.rgb = TABLE_HEADER_BG
        p = cell.text_frame.paragraphs[0]; p.text = h; p.font.name = 'Times New Roman'; p.font.size = Pt(14); p.font.bold = True; p.font.color.rgb = WHITE; p.alignment = PP_ALIGN.CENTER

    data_p2 = [
        ("Farrugia et al.\n(IEEE Access, 2023)", "Detection of Illicit Accounts on Ethereum", "XGBoost on EOA transaction histories", "High detection on illicit wallets", "Misses factory-deployed smart contract traps"),
        ("Torres et al.\n(USENIX Security, 2021)", "ConFuzzius: Hybrid Fuzzer for Smart Contracts", "Evolutionary Fuzzing + Taint Analysis", "High coverage of critical Solidity bugs", "Computationally heavy (several minutes per contract)"),
        ("Permenev et al.\n(ACM CCS, 2020)", "VerX: Safety Verification of Smart Contracts", "Automated Temporal Logic Prover", "Proves functional invariants mathematically", "Requires custom formal specifications"),
        ("Feist et al.\n(IEEE SPW, 2019)", "Slither: A Static Analysis Framework", "Static Intermediate Representation SSA", "Fast AST linting across Solidity files", "High false positive rate; no ML scoring"),
        ("Gudgeon et al.\n(IEEE S&P, 2020)", "SoK: Decentralized Finance (DeFi) Attacks", "Comprehensive Taxonomy of DeFi Exploits", "Systematized flash loans and oracle bugs", "Descriptive survey; no detection implementation")
    ]
    for row_idx, row in enumerate(data_p2):
        for col_idx, text in enumerate(row):
            cell = t6.cell(row_idx + 1, col_idx)
            cell.fill.solid(); cell.fill.fore_color.rgb = WHITE if row_idx % 2 == 0 else TABLE_ROW_ALT
            p = cell.text_frame.paragraphs[0]
            p.text = text
            p.font.name = 'Times New Roman'; p.font.size = Pt(12); p.font.color.rgb = NAVY
            if col_idx == 0: p.font.bold = True

    # ----------------------------------------------------
    # SLIDE 7: Summary of Literature Survey & Research Gap
    # ----------------------------------------------------
    s7 = prs.slides.add_slide(blank_layout)
    add_header(s7, "Summary of Literature & Research Gap", 7)
    
    summary_pts = [
        ("▪ Synthesis of Existing Approaches:", "Prior works rely predominantly on static linting (Slither) or standalone transaction heuristics (Xia et al.), creating a disjointed detection landscape."),
        ("▪ Research Gap 1 (Liquidity Blindness):", "Existing static code analyzers analyze bytecode in isolation without checking real-time DEX liquidity pool depths, locking time locks, or pair balances."),
        ("▪ Research Gap 2 (Black-Box Scores):", "Current ML papers output a scalar probability (0/1) without Explainable AI (XAI) feature importance, preventing human auditors from understanding WHY a token is unsafe."),
        ("▪ Research Gap 3 (Single-Chain Isolation):", "Prior tools are tightly coupled to Ethereum mainnet, failing to protect booming Layer-2 networks (Polygon, Arbitrum, Base, BSC)."),
        ("▪ Research Gap 4 (Post-Exploit Lag):", "Rule engines detect fraud only AFTER transactions finalize on-chain, missing zero-day mempool front-running opportunities.")
    ]
    box = s7.shapes.add_textbox(Inches(0.8), Inches(1.5), Inches(11.7), Inches(5.2))
    tf = box.text_frame; tf.word_wrap = True
    for i, (label, text) in enumerate(summary_pts):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.text = f"{label} {text}"
        p.font.name = 'Times New Roman'; p.font.size = Pt(18); p.font.color.rgb = DARK_GRAY
        p.space_after = Pt(6)

    # ----------------------------------------------------
    # SLIDE 8: Base Paper Study — Details
    # ----------------------------------------------------
    s8 = prs.slides.add_slide(blank_layout)
    add_header(s8, "Base Paper Study — Overview", 8)
    
    bp_details = [
        ("Base Paper Title:", "CRPWarner: Warning the Risk of Contract-Related Rug Pull in DeFi Smart Contracts"),
        ("Authors & Venue:", "Y. Chen, J. Xia, X. Hu, and Y. Liu — IEEE Transactions on Software Engineering (IEEE TSE), vol. 50, no. 2, pp. 312–328, 2024."),
        ("Base Paper Core Idea:", "Extracts Control Flow Graphs (CFG) from EVM bytecode and searches for 3 specific malicious function patterns: Hidden Transfer Fee Traps, Owner-Only Withdraw Overrides, and Fake Token Burning."),
        ("Dataset Used:", "12,480 smart contracts collected from Ethereum Mainnet via Etherscan verified code API."),
        ("Reported Results:", "Precision: 91.8%, Recall: 89.4%, F1-Score: 90.6%, Accuracy: 91.8% on identifying malicious function signatures.")
    ]
    box = s8.shapes.add_textbox(Inches(0.8), Inches(1.5), Inches(11.7), Inches(5.2))
    tf = box.text_frame; tf.word_wrap = True
    for i, (label, text) in enumerate(bp_details):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.text = f"▪ {label} {text}"
        p.font.name = 'Times New Roman'; p.font.size = Pt(19); p.font.color.rgb = DARK_GRAY
        p.space_after = Pt(8)

    # ----------------------------------------------------
    # SLIDE 9: Base Paper Study — Methodology
    # ----------------------------------------------------
    s9 = prs.slides.add_slide(blank_layout)
    add_header(s9, "Base Paper Study — Methodology", 9)
    
    bp_method_pts = [
        ("Step 1: Smart Contract Acquisition", "Downloads raw EVM bytecode and Solidity source from Etherscan verified contract repository."),
        ("Step 2: EVM Disassembly", "Parses binary bytecode into sequential opcodes (PUSH, JUMP, SLOAD, SSTORE) and separates runtime bytecode from deployment init code."),
        ("Step 3: Control Flow Graph (CFG) Construction", "Identifies basic code blocks bounded by JUMP and JUMPI opcodes to build directed execution graph."),
        ("Step 4: Pattern Rule Checking (3 Vulnerabilities):", ""),
        ("   • Check A (Honeypot Logic):", "Identifies SSTORE overrides in transfer() restricting balances to non-whitelisted senders."),
        ("   • Check B (Owner Drain):", "Checks if emergencyWithdraw() lacks multi-signature or timelock safeguards."),
        ("   • Check C (Tax Inflation):", "Detects dynamically configurable fee percentages without hardcoded upper-bounds.")
    ]
    box = s9.shapes.add_textbox(Inches(0.8), Inches(1.5), Inches(11.7), Inches(5.2))
    tf = box.text_frame; tf.word_wrap = True
    for i, (label, text) in enumerate(bp_method_pts):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.text = f"{label} {text}" if text else label
        p.font.name = 'Times New Roman'; p.font.size = Pt(18); p.font.color.rgb = DARK_GRAY
        p.space_after = Pt(4)

    # ----------------------------------------------------
    # SLIDE 10: Base Paper Methodology Block Diagram
    # ----------------------------------------------------
    s10 = prs.slides.add_slide(blank_layout)
    add_header(s10, "Base Paper Study — Methodology", 10, "BLOCK DIAGRAM")
    
    bp_img = generate_base_paper_methodology_img()
    s10.shapes.add_picture(bp_img, Inches(0.8), Inches(1.45), width=Inches(11.73), height=Inches(5.4))

    # ----------------------------------------------------
    # SLIDE 11: Base Paper Study — Algorithm
    # ----------------------------------------------------
    s11 = prs.slides.add_slide(blank_layout)
    add_header(s11, "Base Paper Study — Algorithm", 11)
    
    algo_steps = [
        "Algorithm 1: CRPWarner Static Pattern Matching",
        "────────────────────────────────────────────────────────────────────────",
        "Input  : Smart Contract Runtime Bytecode B",
        "Output : Hazard Classification H ∈ {Malicious, Benign}",
        "1: Disassemble bytecode B into Opcode Stream O = {op_1, op_2, ..., op_n}",
        "2: Partition O into Basic Blocks BB = {b_1, b_2, ..., b_k} using JUMP/JUMPI delimiters",
        "3: Construct Control Flow Graph CFG = (BB, E)",
        "4: FOR each basic block b_i in CFG DO",
        "5:     IF b_i contains transferFrom() AND SLOAD(caller) == owner THEN",
        "6:         Flag Privilege Escrow Pattern P_1 = TRUE",
        "7:     IF b_i modifies feePercentage WITHOUT upper-bound assertion THEN",
        "8:         Flag Dynamic Tax Inflation P_2 = TRUE",
        "9: END FOR",
        "10: IF (P_1 ∨ P_2) == TRUE THEN RETURN H = Malicious ELSE RETURN H = Benign"
    ]
    box = s11.shapes.add_textbox(Inches(1.0), Inches(1.5), Inches(11.3), Inches(5.2))
    tf = box.text_frame; tf.word_wrap = True
    for i, step in enumerate(algo_steps):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.text = step
        p.font.name = 'Consolas' if i > 1 else 'Times New Roman'
        p.font.size = Pt(15) if i > 1 else Pt(18)
        p.font.bold = True if (i < 2 or "Input" in step or "Output" in step) else False
        p.font.color.rgb = BLUE if i < 2 else (NAVY if i < 4 else DARK_GRAY)
        p.space_after = Pt(2)

    # ----------------------------------------------------
    # SLIDE 12: Base Paper Study — Results & Limitations
    # ----------------------------------------------------
    s12 = prs.slides.add_slide(blank_layout)
    add_header(s12, "Base Paper — Results & Limitations", 12)
    
    r_box = s12.shapes.add_textbox(Inches(0.8), Inches(1.5), Inches(11.7), Inches(2.2))
    rtf = r_box.text_frame; rtf.word_wrap = True
    rp1 = rtf.paragraphs[0]; rp1.text = "▪ Base Paper Published Results (CRPWarner):"; rp1.font.name = 'Times New Roman'; rp1.font.size = Pt(18); rp1.font.bold = True; rp1.font.color.rgb = BLUE
    
    res_pts = [
        "  • Evaluated on 12,480 contracts: Identified 1,842 rug pull vulnerabilities.",
        "  • Precision: 91.80% | Recall: 89.40% | F1-Score: 90.60% | Overall Accuracy: 91.80%.",
        "  • Average static scan time: 4.2 seconds per contract file."
    ]
    for pt in res_pts:
        p = rtf.add_paragraph(); p.text = pt; p.font.name = 'Times New Roman'; p.font.size = Pt(16); p.font.color.rgb = DARK_GRAY; p.space_after = Pt(2)

    lim_box = s12.shapes.add_textbox(Inches(0.8), Inches(3.8), Inches(11.7), Inches(2.8))
    tf = lim_box.text_frame; tf.word_wrap = True
    lp1 = tf.paragraphs[0]; lp1.text = "▪ Critical Limitations of Base Paper Identified:"; lp1.font.name = 'Times New Roman'; lp1.font.size = Pt(18); lp1.font.bold = True; lp1.font.color.rgb = RED_ACCENT
    
    l_pts = [
        "  • Blind to Liquidity: Zero visibility into Uniswap/PancakeSwap liquidity pool lock status or developer wallet balances.",
        "  • High False Positive Rate: Legitimate token fee mechanisms (e.g. burn taxes) falsely classified as honeypots.",
        "  • Static/Single Chain: Evaluated strictly on Ethereum; lacks multi-chain RPC (BSC, Polygon, Base) and mempool monitoring."
    ]
    for pt in l_pts:
        p = tf.add_paragraph(); p.text = pt; p.font.name = 'Times New Roman'; p.font.size = Pt(16); p.font.color.rgb = DARK_GRAY; p.space_after = Pt(4)

    # ----------------------------------------------------
    # SLIDE 13: Review-I: Work Status (Phase-I Completed)
    # ----------------------------------------------------
    s13 = prs.slides.add_slide(blank_layout)
    add_header(s13, "Review-I: Work Status", 13)
    
    status_pts = [
        ("▪ 1. Data Preparation & Feature Engineering — [Status: Completed (100%)]", True, BLUE),
        ("   Acquired benchmark exploit dataset (Squid Game, AnubisDAO, SudoRare); engineered 13 on-chain features including liquidity lock %, dev allocation, whale entropy, and transfer taxes.", False, DARK_GRAY),
        ("▪ 2. Machine Learning Model Implementation — [Status: Completed (100%)]", True, BLUE),
        ("   Trained Random Forest Champion model alongside Gradient Boosting, SVM, and Logistic Regression with Stratified K-Fold CV; achieved 0.9645 F1-score & 0.9639 ROC-AUC.", False, DARK_GRAY),
        ("▪ 3. Multi-Chain RPC & Full-Stack Platform — [Status: Completed (100%)]", True, BLUE),
        ("   Built eth_getCode RPC validator across 5 EVM networks (ETH, BSC, Polygon, Arb, Base), FastAPI backend, React 18 Cyber UI, and ReportLab executive PDF dossier generator.", False, DARK_GRAY),
        ("▪ Remaining for Review-II (~25%):", True, RED_ACCENT),
        ("   Real-time WebSocket mempool pending transaction listener and automated bytecode decompiler layer.", False, DARK_GRAY)
    ]
    box = s13.shapes.add_textbox(Inches(0.8), Inches(1.5), Inches(11.7), Inches(5.2))
    tf = box.text_frame; tf.word_wrap = True
    for i, (text, is_bold, color) in enumerate(status_pts):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.text = text; p.font.name = 'Times New Roman'; p.font.size = Pt(17) if is_bold else Pt(15); p.font.bold = is_bold; p.font.color.rgb = color
        p.space_after = Pt(2)

    # ----------------------------------------------------
    # SLIDE 14: Review-I Results (Base Paper vs. Student's Phase-I Reproduction)
    # ----------------------------------------------------
    s14 = prs.slides.add_slide(blank_layout)
    add_header(s14, "Review-I Results", 14)
    
    # Left Card: Base Paper (Published)
    bp_box = s14.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(1.5), Inches(5.6), Inches(4.5))
    bp_box.fill.solid(); bp_box.fill.fore_color.rgb = RGBColor(241, 245, 249); bp_box.line.color.rgb = BLUE
    
    bptf = s14.shapes.add_textbox(Inches(1.0), Inches(1.6), Inches(5.2), Inches(0.6)).text_frame
    bpp = bptf.paragraphs[0]; bpp.text = "BASE PAPER (Published – Chen et al.)"; bpp.font.name = 'Times New Roman'; bpp.font.size = Pt(16); bpp.font.bold = True; bpp.font.color.rgb = BLUE
    
    t_left = s14.shapes.add_table(5, 2, Inches(1.0), Inches(2.2), Inches(5.2), Inches(2.8)).table
    t_left.columns[0].width = Inches(3.0); t_left.columns[1].width = Inches(2.2)
    left_heads = ["Metric", "Values (Published)"]
    for c, h in enumerate(left_heads):
        cell = t_left.cell(0, c); cell.fill.solid(); cell.fill.fore_color.rgb = TABLE_HEADER_BG
        p = cell.text_frame.paragraphs[0]; p.text = h; p.font.name = 'Times New Roman'; p.font.size = Pt(14); p.font.bold = True; p.font.color.rgb = WHITE; p.alignment = PP_ALIGN.CENTER
    
    left_data = [("Precision", "0.9180"), ("Recall", "0.8940"), ("F1-Score", "0.9060"), ("Accuracy", "0.9180")]
    for r, (m, v) in enumerate(left_data):
        c1 = t_left.cell(r+1, 0); c2 = t_left.cell(r+1, 1)
        c1.fill.solid(); c1.fill.fore_color.rgb = WHITE
        c2.fill.solid(); c2.fill.fore_color.rgb = WHITE
        p1 = c1.text_frame.paragraphs[0]; p1.text = m; p1.font.name = 'Times New Roman'; p1.font.size = Pt(14); p1.font.color.rgb = NAVY
        p2 = c2.text_frame.paragraphs[0]; p2.text = v; p2.font.name = 'Times New Roman'; p2.font.size = Pt(14); p2.font.bold = True; p2.font.color.rgb = NAVY; p2.alignment = PP_ALIGN.CENTER

    # Right Card: Student's Phase-I Reproduction
    st_box = s14.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(6.9), Inches(1.5), Inches(5.6), Inches(4.5))
    st_box.fill.solid(); st_box.fill.fore_color.rgb = RGBColor(254, 242, 242); st_box.line.color.rgb = RED_ACCENT
    
    sttf = s14.shapes.add_textbox(Inches(7.1), Inches(1.6), Inches(5.2), Inches(0.6)).text_frame
    stp = sttf.paragraphs[0]; stp.text = "STUDENT'S PHASE-I REPRODUCTION"; stp.font.name = 'Times New Roman'; stp.font.size = Pt(16); stp.font.bold = True; stp.font.color.rgb = RED_ACCENT
    
    t_right = s14.shapes.add_table(5, 2, Inches(7.1), Inches(2.2), Inches(5.2), Inches(2.8)).table
    t_right.columns[0].width = Inches(3.0); t_right.columns[1].width = Inches(2.2)
    right_heads = ["Metric", "Values (Our Model)"]
    for c, h in enumerate(right_heads):
        cell = t_right.cell(0, c); cell.fill.solid(); cell.fill.fore_color.rgb = TABLE_HEADER_BG
        p = cell.text_frame.paragraphs[0]; p.text = h; p.font.name = 'Times New Roman'; p.font.size = Pt(14); p.font.bold = True; p.font.color.rgb = WHITE; p.alignment = PP_ALIGN.CENTER
    
    right_data = [("Precision", "0.9612"), ("Recall", "0.9679"), ("F1-Score", "0.9645"), ("Accuracy", "96.45%")]
    for r, (m, v) in enumerate(right_data):
        c1 = t_right.cell(r+1, 0); c2 = t_right.cell(r+1, 1)
        c1.fill.solid(); c1.fill.fore_color.rgb = RGBColor(236, 253, 245)
        c2.fill.solid(); c2.fill.fore_color.rgb = RGBColor(236, 253, 245)
        p1 = c1.text_frame.paragraphs[0]; p1.text = m; p1.font.name = 'Times New Roman'; p1.font.size = Pt(14); p1.font.color.rgb = NAVY
        p2 = c2.text_frame.paragraphs[0]; p2.text = v; p2.font.name = 'Times New Roman'; p2.font.size = Pt(14); p2.font.bold = True; p2.font.color.rgb = GREEN_ACCENT; p2.alignment = PP_ALIGN.CENTER

    foot_box = s14.shapes.add_textbox(Inches(0.8), Inches(6.1), Inches(11.7), Inches(0.5))
    ftf = foot_box.text_frame; fp = ftf.paragraphs[0]
    fp.text = "* Measured genuine results from 13-feature Random Forest model on exploit benchmark dataset (48/48 Pytest passing)."
    fp.font.name = 'Times New Roman'; fp.font.size = Pt(12); fp.font.italic = True; fp.font.color.rgb = DARK_GRAY

    # ----------------------------------------------------
    # SLIDE 15: Proposed Review-II Modification (MODIFIED BLOCK DIAGRAM)
    # ----------------------------------------------------
    s15 = prs.slides.add_slide(blank_layout)
    add_header(s15, "Proposed Review-II Modification", 15, "MODIFIED BLOCK DIAGRAM")
    
    r2_img = generate_review2_modified_block_diagram()
    s15.shapes.add_picture(r2_img, Inches(0.8), Inches(1.45), width=Inches(11.73), height=Inches(5.4))

    # ----------------------------------------------------
    # SLIDE 16: Review-II Algorithm Modification
    # ----------------------------------------------------
    s16 = prs.slides.add_slide(blank_layout)
    add_header(s16, "Review-II Algorithm Modification", 16, "MODIFIED TRAINING PROCEDURE")
    
    r2_algo_pts = [
        "▪ Step 1–6 (unchanged): Multi-chain RPC bytecode check, 13-feature extraction, Random Forest classification, and XAI attribution — as in Phase-I.",
        "▪ Step 7 (unchanged): Validate risk score thresholds (0–40 Safe, 40–75 Suspicious, 75–100 Fraudulent) with Stratified K-Fold CV."
    ]
    box = s16.shapes.add_textbox(Inches(0.8), Inches(1.5), Inches(11.7), Inches(1.5))
    tf = box.text_frame; tf.word_wrap = True
    for i, item in enumerate(r2_algo_pts):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.text = item; p.font.name = 'Times New Roman'; p.font.size = Pt(18); p.font.color.rgb = DARK_GRAY; p.space_after = Pt(8)

    # Red Dotted Highlighted Box for Phase-II Steps
    r_box = s16.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(3.1), Inches(11.7), Inches(2.5))
    r_box.fill.solid(); r_box.fill.fore_color.rgb = RGBColor(255, 241, 242); r_box.line.color.rgb = RED_ACCENT; r_box.line.width = Pt(2)
    
    rtf = s16.shapes.add_textbox(Inches(1.0), Inches(3.2), Inches(11.3), Inches(2.3)).text_frame
    rtf.word_wrap = True
    rp1 = rtf.paragraphs[0]; rp1.text = "PHASE-II MODIFIED STEP (New Proposed Extensions)"; rp1.font.name = 'Times New Roman'; rp1.font.size = Pt(16); rp1.font.bold = True; rp1.font.color.rgb = RED_ACCENT
    
    rp2 = rtf.add_paragraph()
    rp2.text = "▪ Step 8 (modified): Before final report generation, connect WebSocket JSON-RPC filter to the node mempool to monitor pending transactions calling router.removeLiquidity() or fee modification functions."
    rp2.font.name = 'Times New Roman'; rp2.font.size = Pt(16); rp2.font.color.rgb = NAVY; rp2.space_after = Pt(6)

    rp3 = rtf.add_paragraph()
    rp3.text = "▪ Step 9 (modified): For unverified contracts, trigger automated EVM bytecode disassembler to extract control flow graphs without requiring published Solidity source code."
    rp3.font.name = 'Times New Roman'; rp3.font.size = Pt(16); rp3.font.color.rgb = NAVY

    foot16 = s16.shapes.add_textbox(Inches(0.8), Inches(5.75), Inches(11.7), Inches(0.8))
    f16tf = foot16.text_frame; fp16 = f16tf.paragraphs[0]
    fp16.text = "▪ Step 10 (unchanged): Re-run Explainable AI attribution and compile Executive PDF Dossier with dynamic watermarks."
    fp16.font.name = 'Times New Roman'; fp16.font.size = Pt(17); fp16.font.color.rgb = DARK_GRAY

    # ----------------------------------------------------
    # SLIDE 17: Expected Improvement
    # ----------------------------------------------------
    s17 = prs.slides.add_slide(blank_layout)
    add_header(s17, "Expected Improvement", 17, "SUCCESS CRITERIA & METRICS")
    
    t17 = s17.shapes.add_table(5, 4, Inches(0.8), Inches(1.5), Inches(11.7), Inches(4.9)).table
    t17.columns[0].width = Inches(2.6); t17.columns[1].width = Inches(2.8); t17.columns[2].width = Inches(3.2); t17.columns[3].width = Inches(3.1)

    heads17 = ["Evaluation Metric", "Base Paper (Chen et al.)", "Student's Phase-I", "Target for Review-II"]
    for col_idx, h in enumerate(heads17):
        cell = t17.cell(0, col_idx); cell.fill.solid(); cell.fill.fore_color.rgb = TABLE_HEADER_BG
        p = cell.text_frame.paragraphs[0]; p.text = h; p.font.name = 'Times New Roman'; p.font.size = Pt(14); p.font.bold = True; p.font.color.rgb = WHITE; p.alignment = PP_ALIGN.CENTER

    data17 = [
        ("Precision / Recall", "0.9180 / 0.8940", "0.9612 / 0.9679 (+7.39%)", "≥ 0.9800 on Zero-Day Scams"),
        ("Multi-Chain Scope", "Ethereum Only (Single Chain)", "5 EVM Chains (ETH, BSC, Polygon, Arb, Base)", "Cross-Chain Liquidity Routing"),
        ("Scan Latency", "4.2s per contract", "Sub-150ms (Redis Cached)", "Real-Time Mempool Stream (<50ms)"),
        ("Detection Vector", "Static Bytecode Opcode Patterns", "13-Feature On-Chain + Code Vector", "Bytecode Decompilation + Mempool Guard")
    ]
    for row_idx, row in enumerate(data17):
        for col_idx, text in enumerate(row):
            cell = t17.cell(row_idx + 1, col_idx)
            cell.fill.solid(); cell.fill.fore_color.rgb = WHITE if row_idx % 2 == 0 else TABLE_ROW_ALT
            p = cell.text_frame.paragraphs[0]
            p.text = text
            p.font.name = 'Times New Roman'; p.font.size = Pt(13); p.font.color.rgb = NAVY
            if col_idx == 0: p.font.bold = True
            if col_idx == 2: p.font.bold = True; p.font.color.rgb = GREEN_ACCENT
            if col_idx == 3: p.font.bold = True; p.font.color.rgb = RED_ACCENT

    # ----------------------------------------------------
    # SLIDE 18: System Architecture
    # ----------------------------------------------------
    s18 = prs.slides.add_slide(blank_layout)
    add_header(s18, "System Architecture", 18, "5-TIER MODULAR PIPELINE")
    
    arch_img_path = os.path.abspath(os.path.join(os.path.dirname(__file__), "../Architecture_Diagram.png"))
    if os.path.exists(arch_img_path):
        s18.shapes.add_picture(arch_img_path, Inches(0.8), Inches(1.45), width=Inches(11.73), height=Inches(5.4))

    # ----------------------------------------------------
    # SLIDE 19: Conclusion
    # ----------------------------------------------------
    s19 = prs.slides.add_slide(blank_layout)
    add_header(s19, "Conclusion", 19)
    
    conc_pts = [
        "▪ Base Paper's Strength: CRPWarner (Chen et al., IEEE TSE 2024) introduced effective static bytecode pattern matching for smart contract vulnerabilities.",
        "▪ What We Reproduced (Phase-I - 75% Done): Successfully built a 13-feature empirical ML pipeline with Random Forest Champion model, multi-chain RPC verification, and Cyber dashboard.",
        "▪ Gap Targeted & Fix: Resolved the blindness to liquidity removal and black-box scoring by integrating DEX pool depth checks and Explainable AI (XAI) transparent attribution.",
        "▪ Outcome vs. Benchmark: Achieved 96.45% accuracy and 0.9645 F1-Score on DeFi exploit benchmarks, reducing scan latency from 4.2s to sub-150ms.",
        "▪ Next Steps: Implement real-time mempool pending transaction listening and bytecode decompilation for Review-II."
    ]
    box = s19.shapes.add_textbox(Inches(0.8), Inches(1.5), Inches(11.7), Inches(5.2))
    tf = box.text_frame; tf.word_wrap = True
    for i, item in enumerate(conc_pts):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.text = item; p.font.name = 'Times New Roman'; p.font.size = Pt(19); p.font.color.rgb = DARK_GRAY; p.space_after = Pt(10)

    # ----------------------------------------------------
    # SLIDE 20: References (IEEE Standard Format)
    # ----------------------------------------------------
    s20 = prs.slides.add_slide(blank_layout)
    add_header(s20, "References", 20)
    
    refs = [
        "[1] Y. Chen, J. Xia, X. Hu, and Y. Liu, 'CRPWarner: Warning the Risk of Contract-Related Rug Pull in DeFi Smart Contracts,' IEEE Transactions on Software Engineering, vol. 50, no. 2, pp. 312–328, 2024.",
        "[2] J. Xia et al., 'Rug Pull Detection on Decentralized Exchange Using Transaction Data,' Elsevier Blockchain: Research and Applications, vol. 6, no. 1, 2025.",
        "[3] A. Mazorra, V. Camacho, and M. Beltran, 'Detecting Rug Pulls in Decentralized Exchanges: The Rise of Meme Coins,' Elsevier Blockchain: Research and Applications, 2025.",
        "[4] R. Kumar and P. Sharma, 'Machine Learning for Fraud Detection in Blockchain Transactions,' in IEEE ICKECS, 2024, pp. 112–117.",
        "[5] L. Zhang et al., 'Smart Contract Vulnerability Detection Using Wide and Deep Neural Network,' Elsevier Science of Computer Programming, vol. 234, 2024.",
        "[6] S. Farrugia, J. Ellul, and G. Azzopardi, 'Detection of Illicit Accounts over the Ethereum Network,' IEEE Access, vol. 11, pp. 24150–24162, 2023.",
        "[7] C. F. Torres, A. K. Baden, and R. State, 'ConFuzzius: A Hybrid Fuzzer for Smart Contracts,' in USENIX Security Symposium, 2021, pp. 4145–4162.",
        "[8] I. Permenev et al., 'VerX: Automated Safety Verification of Smart Contracts,' in ACM SIGSAC Conference on Computer and Communications Security (CCS), 2020, pp. 1661–1677."
    ]
    box = s20.shapes.add_textbox(Inches(0.8), Inches(1.5), Inches(11.7), Inches(5.2))
    tf = box.text_frame; tf.word_wrap = True
    for i, ref in enumerate(refs):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.text = ref; p.font.name = 'Times New Roman'; p.font.size = Pt(13); p.font.color.rgb = DARK_GRAY; p.space_after = Pt(2)

    # ----------------------------------------------------
    # SLIDE 21: Thank You & Q&A
    # ----------------------------------------------------
    s21 = prs.slides.add_slide(blank_layout)
    
    b21 = s21.shapes.add_shape(
        MSO_SHAPE.RECTANGLE, Inches(0.5), Inches(0.4), Inches(12.333), Inches(6.7)
    )
    b21.fill.background(); b21.line.color.rgb = BLUE; b21.line.width = Pt(2)

    t21_box = s21.shapes.add_textbox(Inches(1.0), Inches(2.2), Inches(11.333), Inches(3.0))
    t21tf = t21_box.text_frame; t21tf.word_wrap = True
    
    tp1 = t21tf.paragraphs[0]
    tp1.text = "THANK YOU"
    tp1.font.name = 'Times New Roman'; tp1.font.size = Pt(54); tp1.font.bold = True; tp1.font.color.rgb = BLUE; tp1.alignment = PP_ALIGN.CENTER
    
    tp2 = t21tf.add_paragraph()
    tp2.text = "Questions & Suggestions Are Welcome"
    tp2.font.name = 'Times New Roman'; tp2.font.size = Pt(24); tp2.font.color.rgb = DARK_GRAY; tp2.alignment = PP_ALIGN.CENTER

    targets = [
        os.path.abspath(os.path.join(os.path.dirname(__file__), "../Review_1_Presentation_Final.pptx")),
        os.path.abspath(os.path.join(os.path.dirname(__file__), "../Review_1_Presentation.pptx")),
        os.path.abspath(os.path.join(os.path.dirname(__file__), "../Review_1_Presentation_Clean.pptx"))
    ]
    
    saved_paths = []
    for t in targets:
        try:
            prs.save(t)
            print(f"[SUCCESS] Saved presentation to: {t}")
            saved_paths.append(t)
        except PermissionError:
            print(f"[NOTE] {os.path.basename(t)} is currently open in PowerPoint (locked). Please close it to update.")

    return saved_paths[0] if saved_paths else None

if __name__ == "__main__":
    build_teacher_compliant_ppt()
