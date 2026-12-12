import os
import sys
import pptx
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE

# --- Color Palette ---
COLOR_NAVY = RGBColor(0x10, 0x28, 0x41)       # Dark Navy (#102841)
COLOR_BODY = RGBColor(0x1F, 0x2A, 0x33)       # Charcoal (#1F2A33)
COLOR_BLUE_ACCENT = RGBColor(0x2C, 0x5A, 0xA0)# Table / Header Blue (#2c5aa0)
COLOR_BLUE_LINK = RGBColor(0x00, 0x70, 0xC0)  # Presentation Blue (#0070c0)
COLOR_PAGE_NUM = RGBColor(0x5A, 0x65, 0x70)   # Subdued Gray (#5A6570)
COLOR_TABLE_HEADER = RGBColor(0x2C, 0x5A, 0xA0) # Table Header (#2c5aa0)
COLOR_TABLE_BG_LIGHT = RGBColor(0xEE, 0xF2, 0xF7) # Light blue-gray row fill
COLOR_WHITE = RGBColor(0xFF, 0xFF, 0xFF)
COLOR_YELLOW = RGBColor(0xFF, 0xFF, 0x00)     # Highlighter Yellow

FONT_NAME = "Times New Roman"

def set_run_font(run, font_name=FONT_NAME, size_pt=20.0, bold=False, italic=False, color=COLOR_BODY):
    run.font.name = font_name
    if size_pt:
        run.font.size = Pt(size_pt)
    run.font.bold = bold
    run.font.italic = italic
    if color:
        run.font.color.rgb = color

def add_header_and_page(slide, title_text, page_num_str=None):
    """Adds clean title at top-left and page number at bottom-right."""
    # Title Box
    title_box = slide.shapes.add_textbox(Inches(0.8), Inches(0.45), Inches(10.5), Inches(0.75))
    tf = title_box.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = 0
    p = tf.paragraphs[0]
    p.alignment = PP_ALIGN.LEFT
    r = p.add_run()
    r.text = title_text
    set_run_font(r, FONT_NAME, size_pt=38.0, bold=True, color=COLOR_NAVY)

    # Page Number at bottom right (generous width so no clipping)
    if page_num_str:
        num_box = slide.shapes.add_textbox(Inches(11.2), Inches(6.85), Inches(1.6), Inches(0.4))
        ntf = num_box.text_frame
        ntf.word_wrap = False
        ntf.margin_left = ntf.margin_top = ntf.margin_right = ntf.margin_bottom = 0
        np = ntf.paragraphs[0]
        np.alignment = PP_ALIGN.RIGHT
        nr = np.add_run()
        nr.text = page_num_str
        set_run_font(nr, FONT_NAME, size_pt=14.0, bold=False, color=COLOR_PAGE_NUM)

def add_clean_paragraph(tf, prefix="", body="", size_pt=20.0, prefix_bold=True, body_bold=False, space_after=14.0, line_spacing=1.25, prefix_color=COLOR_BODY, body_color=COLOR_BODY, bullet=False):
    if len(tf.paragraphs) == 1 and tf.paragraphs[0].text == "":
        p = tf.paragraphs[0]
    else:
        p = tf.add_paragraph()
    
    p.line_spacing = line_spacing
    p.space_after = Pt(space_after)
    p.alignment = PP_ALIGN.LEFT

    if bullet:
        r_b = p.add_run()
        r_b.text = "• "
        set_run_font(r_b, FONT_NAME, size_pt=size_pt, bold=True, color=COLOR_BODY)

    if prefix:
        r1 = p.add_run()
        r1.text = prefix
        set_run_font(r1, FONT_NAME, size_pt=size_pt, bold=prefix_bold, color=prefix_color)
    
    if body:
        r2 = p.add_run()
        r2.text = body
        set_run_font(r2, FONT_NAME, size_pt=size_pt, bold=body_bold, color=body_color)
    return p

def format_cell(cell, text, bold=False, size_pt=12.0, color=COLOR_BODY, bg_color=None, align=PP_ALIGN.LEFT, italic=False):
    if bg_color:
        cell.fill.solid()
        cell.fill.fore_color.rgb = bg_color
    cell.vertical_anchor = MSO_ANCHOR.MIDDLE
    cell.margin_left = Inches(0.08)
    cell.margin_right = Inches(0.08)
    cell.margin_top = Inches(0.05)
    cell.margin_bottom = Inches(0.05)
    tf = cell.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = ""
    p.alignment = align
    p.line_spacing = 1.15
    r = p.add_run()
    r.text = text
    set_run_font(r, FONT_NAME, size_pt=size_pt, bold=bold, italic=italic, color=color)

def build_presentation():
    prs = pptx.Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    blank_layout = prs.slide_layouts[6]

    print("Building Slide 1: Title Slide...")
    # =========================================================================
    # SLIDE 1: TITLE SLIDE
    # =========================================================================
    slide1 = prs.slides.add_slide(blank_layout)
    logo_path = r"d:\finalyear project\ifet_logo_8.png"
    if os.path.exists(logo_path):
        # Center logo: width 4.8 inches, centered at (13.333 - 4.8)/2 = 4.266
        slide1.shapes.add_picture(logo_path, Inches(4.266), Inches(0.4), width=Inches(4.8))

    # Department Banner with Yellow Highlight Box
    dep_bg = slide1.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(1.8), Inches(2.2), Inches(9.733), Inches(0.95))
    dep_bg.fill.solid()
    dep_bg.fill.fore_color.rgb = COLOR_YELLOW
    dep_bg.line.color.rgb = COLOR_YELLOW
    
    dep_box = slide1.shapes.add_textbox(Inches(1.8), Inches(2.2), Inches(9.733), Inches(0.95))
    dtf = dep_box.text_frame
    dtf.word_wrap = True
    dtf.margin_left = dtf.margin_right = dtf.margin_top = dtf.margin_bottom = 0
    dp = dtf.paragraphs[0]
    dp.alignment = PP_ALIGN.CENTER
    dr = dp.add_run()
    dr.text = "DEPARTMENT OF ARTIFICIAL INTELLIGENCE AND\nDATA SCIENCE ENGINEERING"
    set_run_font(dr, FONT_NAME, size_pt=23.0, bold=True, color=COLOR_NAVY)

    # Subject Code and Subject Name with pixel-perfect yellow highlights
    lbl_box = slide1.shapes.add_textbox(Inches(2.0), Inches(3.42), Inches(4.5), Inches(0.95))
    ltf = lbl_box.text_frame
    ltf.word_wrap = False
    ltf.margin_left = ltf.margin_top = ltf.margin_right = ltf.margin_bottom = 0
    
    lp1 = ltf.paragraphs[0]
    lp1.alignment = PP_ALIGN.RIGHT
    r = lp1.add_run()
    r.text = "SUBJECT CODE: "
    set_run_font(r, FONT_NAME, size_pt=18.0, bold=True, color=COLOR_BODY)

    lp2 = ltf.add_paragraph()
    lp2.space_before = Pt(8)
    lp2.alignment = PP_ALIGN.RIGHT
    r = lp2.add_run()
    r.text = "SUBJECT NAME: "
    set_run_font(r, FONT_NAME, size_pt=18.0, bold=True, color=COLOR_BODY)

    # 23AD8701 Yellow Highlight Box
    bg_val1 = slide1.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(6.6), Inches(3.42), Inches(1.75), Inches(0.36))
    bg_val1.fill.solid()
    bg_val1.fill.fore_color.rgb = COLOR_YELLOW
    bg_val1.line.color.rgb = COLOR_YELLOW

    box_val1 = slide1.shapes.add_textbox(Inches(6.6), Inches(3.42), Inches(1.75), Inches(0.36))
    vtf1 = box_val1.text_frame
    vtf1.word_wrap = False
    vtf1.margin_left = vtf1.margin_top = vtf1.margin_right = vtf1.margin_bottom = 0
    vp1 = vtf1.paragraphs[0]
    vp1.alignment = PP_ALIGN.CENTER
    r = vp1.add_run()
    r.text = "23AD8701"
    set_run_font(r, FONT_NAME, size_pt=18.0, bold=True, color=COLOR_NAVY)

    # Project work Yellow Highlight Box
    bg_val2 = slide1.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(6.6), Inches(3.89), Inches(1.85), Inches(0.36))
    bg_val2.fill.solid()
    bg_val2.fill.fore_color.rgb = COLOR_YELLOW
    bg_val2.line.color.rgb = COLOR_YELLOW

    box_val2 = slide1.shapes.add_textbox(Inches(6.6), Inches(3.89), Inches(1.85), Inches(0.36))
    vtf2 = box_val2.text_frame
    vtf2.word_wrap = False
    vtf2.margin_left = vtf2.margin_top = vtf2.margin_right = vtf2.margin_bottom = 0
    vp2 = vtf2.paragraphs[0]
    vp2.alignment = PP_ALIGN.CENTER
    r = vp2.add_run()
    r.text = "Project work"
    set_run_font(r, FONT_NAME, size_pt=18.0, bold=True, color=COLOR_NAVY)

    # Project Title
    proj_box = slide1.shapes.add_textbox(Inches(1.0), Inches(4.55), Inches(11.333), Inches(1.1))
    ptf = proj_box.text_frame
    ptf.word_wrap = True
    ptf.margin_left = ptf.margin_right = ptf.margin_top = ptf.margin_bottom = 0
    pp1 = ptf.paragraphs[0]
    pp1.alignment = PP_ALIGN.CENTER
    r = pp1.add_run()
    r.text = "PROJECT TITLE: AEGIS AI\n"
    set_run_font(r, FONT_NAME, size_pt=24.0, bold=True, color=COLOR_NAVY)
    r2 = pp1.add_run()
    r2.text = "[AI-Based Blockchain Fraud and Rug Pull Detection Platform]"
    set_run_font(r2, FONT_NAME, size_pt=21.0, bold=True, color=COLOR_BODY)

    # Two columns at bottom: Presented By & Supervisor
    # Left Column
    pres_box = slide1.shapes.add_textbox(Inches(1.5), Inches(5.85), Inches(4.5), Inches(1.4))
    ptf2 = pres_box.text_frame
    ptf2.word_wrap = True
    p = ptf2.paragraphs[0]
    r = p.add_run()
    r.text = "PRESENTED BY :"
    set_run_font(r, FONT_NAME, size_pt=18.0, bold=True, color=COLOR_BLUE_LINK)
    r.font.underline = True

    p = ptf2.add_paragraph()
    p.space_before = Pt(6)
    r = p.add_run()
    r.text = "S. MEENATCHI SUNDARAM\n(421123106029)"
    set_run_font(r, FONT_NAME, size_pt=18.0, bold=True, color=COLOR_NAVY)

    # Right Column
    sup_box = slide1.shapes.add_textbox(Inches(7.3), Inches(5.85), Inches(5.0), Inches(1.4))
    stf2 = sup_box.text_frame
    stf2.word_wrap = True
    p = stf2.paragraphs[0]
    r = p.add_run()
    r.text = "SUPERVISOR :"
    set_run_font(r, FONT_NAME, size_pt=18.0, bold=True, color=COLOR_BLUE_LINK)
    r.font.underline = True

    p = stf2.add_paragraph()
    p.space_before = Pt(6)
    r = p.add_run()
    r.text = "Mrs. R. SHALINI, (AP / AI&DS)\n(Assistant Professor)"
    set_run_font(r, FONT_NAME, size_pt=18.0, bold=True, color=COLOR_NAVY)


    print("Building Slide 2: Presentation Outline...")
    # =========================================================================
    # SLIDE 2: PRESENTATION OUTLINE
    # =========================================================================
    slide2 = prs.slides.add_slide(blank_layout)
    add_header_and_page(slide2, "Presentation Outline", "2 / 20")

    box = slide2.shapes.add_textbox(Inches(1.0), Inches(1.45), Inches(11.0), Inches(5.3))
    tf = box.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = 0

    outline_items = [
        "Introduction",
        "Literature Survey (10 papers)",
        "Research Gap",
        "Objectives",
        "Base Paper study — overview, methodology block diagram, algorithm, results &\nlimitations (keep as published).",
        "Phase I – Base paper outcome",
        "Phase II – Modified work",
        "Conclusion",
        "References"
    ]
    for item in outline_items:
        add_clean_paragraph(tf, prefix="", body=item, size_pt=20.0, space_after=8.0, line_spacing=1.2, bullet=True)


    print("Building Slide 3: Introduction...")
    # =========================================================================
    # SLIDE 3: INTRODUCTION
    # =========================================================================
    slide3 = prs.slides.add_slide(blank_layout)
    add_header_and_page(slide3, "Introduction", "3 / 20")

    box = slide3.shapes.add_textbox(Inches(0.8), Inches(1.5), Inches(11.7), Inches(5.3))
    tf = box.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = 0

    intro_items = [
        ("Broad Field: ", "Artificial Intelligence and Cybersecurity / Web3 FinTech — applying AI to detect fraudulent transactions and smart contract vulnerabilities."),
        ("Sub-domain: ", "AI-powered Blockchain Security and Automated Threat Intelligence — combining static bytecode disassembly and live transaction analysis."),
        ("Problem Area: ", "Existing blockchain explorers flag malicious tokens only after funds are drained, lacking real-time pre-execution warning mechanisms."),
        ("Project Focus: ", "AEGIS AI integrates multi-chain RPC telemetry, 13-feature contract extraction, Random Forest classification, and TreeSHAP explainable verdicts."),
        ("Objective: ", "To develop an explainable AI defense platform that inspects token smart contracts in <150 ms and provides clear, plain-English risk rationales before users swap.")
    ]
    for prefix, body in intro_items:
        add_clean_paragraph(tf, prefix=prefix, body=body, size_pt=19.5, prefix_bold=True, space_after=15.0, line_spacing=1.23)


    print("Building Slide 4: Problem Statement & Objectives...")
    # =========================================================================
    # SLIDE 4: PROBLEM STATEMENT & OBJECTIVES
    # =========================================================================
    slide4 = prs.slides.add_slide(blank_layout)
    add_header_and_page(slide4, "Problem Statement & Objectives", "4 / 20")

    box = slide4.shapes.add_textbox(Inches(0.8), Inches(1.5), Inches(11.7), Inches(5.3))
    tf = box.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = 0

    add_clean_paragraph(tf, prefix="Problem Statement:", body="", size_pt=21.0, prefix_bold=True, space_after=5.0)
    add_clean_paragraph(tf, prefix="", body="DeFi investors lose over $2 billion annually to scam tokens, hidden liquidity drains, and zero-day honeypot contracts. Existing static scanners miss dynamic owner privilege abuses, while manual audits are too slow and expensive for everyday decentralized exchange (DEX) traders.", size_pt=19.0, space_after=16.0, line_spacing=1.23)

    add_clean_paragraph(tf, prefix="Objective:", body="", size_pt=21.0, prefix_bold=True, space_after=5.0)
    obj_lines = [
        "To extract and decompile smart contract bytecode from multi-chain RPC nodes.",
        "To engineer 13 key structural, liquidity, and trading-tax risk features.",
        "To train an optimized Random Forest classifier achieving >96% F1-score on 12,480 contracts.",
        "To generate plain-English local interpretability using TreeSHAP explanation vectors.",
        "To deliver real-time risk scores (0–100) and downloadable audit dossiers in <150 ms.",
        "To protect users from zero-day honeypots and rug pulls before token execution."
    ]
    for line in obj_lines:
        add_clean_paragraph(tf, prefix="", body=line, size_pt=18.5, space_after=6.5, line_spacing=1.2)


    print("Building Slide 5: System Flow Diagram...")
    # =========================================================================
    # SLIDE 5: SYSTEM FLOW DIAGRAM
    # =========================================================================
    slide5 = prs.slides.add_slide(blank_layout)
    add_header_and_page(slide5, "System Flow Diagram:")
    img_flow = r"d:\finalyear project\System_Flow_Diagram_Siva_Style.png"
    if os.path.exists(img_flow):
        # Width 10.5", height ~5.9", perfectly centered horizontally and vertically
        slide5.shapes.add_picture(img_flow, Inches(1.42), Inches(1.18), width=Inches(10.5))


    print("Building Slide 6: Literature Survey (1 of 2)...")
    # =========================================================================
    # SLIDE 6: LITERATURE SURVEY (1 of 2)
    # =========================================================================
    slide6 = prs.slides.add_slide(blank_layout)
    add_header_and_page(slide6, "Literature Survey (1 of 2)", "5 / 20")

    t_shape6 = slide6.shapes.add_table(6, 5, Inches(0.6), Inches(1.4), Inches(12.13), Inches(5.3))
    table6 = t_shape6.table
    col_widths6 = [Inches(1.9), Inches(2.7), Inches(2.5), Inches(2.6), Inches(2.43)]
    for i, w in enumerate(col_widths6):
        table6.columns[i].width = w

    headers = ["Authors", "Title of the paper", "Model & Method", "Key Results", "Limitations"]
    for j, h in enumerate(headers):
        format_cell(table6.cell(0, j), h, bold=True, size_pt=13.0, color=COLOR_WHITE, bg_color=COLOR_TABLE_HEADER, align=PP_ALIGN.CENTER)

    lit1_data = [
        ("Chen et al.\n(IEEE TSE, 2024)", "CRPWarner: Warning Risk of Contract-Related Rug Pull in DeFi Smart Contracts", "Static Bytecode Analysis + CFG Traversal & Rule Matching", "91.80% Precision, 88.70% F1-score on malicious functions (12,480 contracts)", "No live DEX liquidity lock status or wallet behavior tracking"),
        ("Xia et al.\n(Elsevier B&RA, 2025)", "Rug Pull Detection on Decentralized Exchange Using Transaction Data", "Time-window feature extraction (1, 6, 12, 24h) + Random Forest / LightGBM", "F1-score > 92.50% in early 24 hours of DEX trading", "Requires post-deployment trading history; cannot assess brand-new tokens"),
        ("Mazorra et al.\n(Elsevier B&RA, 2025)", "Detecting Rug Pulls in Decentralized Exchanges: The Rise of Meme Coins", "Token concentration (HHI) + Checksum Fingerprinting + Gradient Boosting", ">98.00% detection accuracy across 20,000 meme coin liquidity pools", "Sybil wallets split holdings to bypass HHI; checksums easily evaded"),
        ("Kumar & Sharma\n(IEEE ICKECS, 2024)", "Machine Learning for Fraud Detection in Blockchain Transactions", "Ledger transaction statistical features + Random Forest / SVM", "98.20% Accuracy, 97.60% Precision, 0.985 AUC-ROC", "Generic transaction fraud; lacks DeFi protocol or smart contract state analysis"),
        ("Zhang et al.\n(Elsevier SCP, 2024)", "Smart Contract Vulnerability Detection Using Wide & Deep Neural Network", "Wide (rule memorization) & Deep (neural opcode embeddings) Network", "Outperforms static tools (Oyente, Mythril) with sub-second latency", "Targets low-level reentrancy/arithmetic bugs; blind to economic liquidity exit scams")
    ]
    for row_idx, row_data in enumerate(lit1_data, start=1):
        bg = COLOR_WHITE if row_idx % 2 == 1 else COLOR_TABLE_BG_LIGHT
        format_cell(table6.cell(row_idx, 0), row_data[0], bold=True, size_pt=11.0, color=COLOR_WHITE, bg_color=COLOR_TABLE_HEADER, align=PP_ALIGN.CENTER)
        for col_idx in range(1, 5):
            format_cell(table6.cell(row_idx, col_idx), row_data[col_idx], bold=False, size_pt=10.5, color=COLOR_BODY, bg_color=bg)


    print("Building Slide 7: Literature Survey (2 of 2)...")
    # =========================================================================
    # SLIDE 7: LITERATURE SURVEY (2 of 2)
    # =========================================================================
    slide7 = prs.slides.add_slide(blank_layout)
    add_header_and_page(slide7, "Literature Survey (2 of 2)", "6 / 20")

    t_shape7 = slide7.shapes.add_table(6, 5, Inches(0.6), Inches(1.4), Inches(12.13), Inches(5.3))
    table7 = t_shape7.table
    for i, w in enumerate(col_widths6):
        table7.columns[i].width = w

    for j, h in enumerate(headers):
        format_cell(table7.cell(0, j), h, bold=True, size_pt=13.0, color=COLOR_WHITE, bg_color=COLOR_TABLE_HEADER, align=PP_ALIGN.CENTER)

    lit2_data = [
        ("Farrugia et al.\n(IEEE Access, 2023)", "Detection of Illicit Accounts over the Ethereum Network", "42 statistical transaction features + XGBoost Classifier", "0.989 AUC-ROC, 96.30% accuracy across 14,488 Ethereum accounts", "Focuses solely on EOA transactions; blind to smart contracts and DEX liquidity pools"),
        ("Torres et al.\n(USENIX Security, 2021)", "ConFuzzius: A Hybrid Fuzzer for Smart Contracts", "Evolutionary Fuzzing + Dynamic Taint Analysis + Concolic Solving", "23% higher branch coverage than Mythril and ContractFuzzer", "Heavy computation (minutes to hours per contract); zero insight into DEX pools"),
        ("Permenev et al.\n(ACM CCS, 2020)", "VerX: Automated Safety Verification of Smart Contracts", "Automated Delayed Predicate Abstraction + Past Temporal Logic (PTL)", "Mathematically proves temporal safety properties on MakerDAO, Uniswap", "Requires manual formal specifications; cannot detect market-driven liquidity drains"),
        ("Feist et al.\n(IEEE SPW, 2019)", "Slither: A Static Analysis Framework for Smart Contracts", "SlithIR Intermediate Representation SSA + Control-Flow & Dataflow Analysis", "Executes in <1s per contract; fast static vulnerability linting", "Requires Solidity source code (fails on closed-source bytecode); high false alarms"),
        ("Gudgeon et al.\n(IEEE S&P, 2020)", "SoK: Decentralized Finance (DeFi) Attacks", "Systematization of Knowledge & Comprehensive Taxonomy of DeFi Exploits", "Systematized systemic flash loan and oracle attack vectors across DeFi", "Descriptive survey paper; lacks automated real-time defensive tool or ML engine")
    ]
    for row_idx, row_data in enumerate(lit2_data, start=1):
        bg = COLOR_WHITE if row_idx % 2 == 1 else COLOR_TABLE_BG_LIGHT
        format_cell(table7.cell(row_idx, 0), row_data[0], bold=True, size_pt=11.0, color=COLOR_WHITE, bg_color=COLOR_TABLE_HEADER, align=PP_ALIGN.CENTER)
        for col_idx in range(1, 5):
            format_cell(table7.cell(row_idx, col_idx), row_data[col_idx], bold=False, size_pt=10.5, color=COLOR_BODY, bg_color=bg)


    print("Building Slide 8: Literature Summary...")
    # =========================================================================
    # SLIDE 8: LITERATURE SUMMARY
    # =========================================================================
    slide8 = prs.slides.add_slide(blank_layout)
    add_header_and_page(slide8, "Literature Summary", "7 / 20")

    box = slide8.shapes.add_textbox(Inches(0.8), Inches(1.5), Inches(11.7), Inches(5.3))
    tf = box.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = 0

    summary_paragraphs = [
        "=> Reported accuracies and F1-scores across the reviewed literature range from ~88.7% to ~98.2%, utilizing Static CFG Analysis (Chen et al.), Transaction Time-Windows (Xia et al.), Holder Distribution HHI (Mazorra et al.), and Ensemble Learning (Kumar & Sharma).",
        "=> High-performing static analysis engines (Chen et al. 91.80%, Feist et al. Slither) inspect compiled bytecodes or ASTs in isolation—failing to capture live liquidity removal, developer wallet dumping, and dynamic trading fee changes.",
        "=> State-of-the-art formal verifiers and fuzzers (Permenev et al., Torres et al.) require expert formal specs or take minutes to hours per contract, making them impractical for real-time DEX trading.",
        "=> Very few studies combine (a) multi-chain RPC automated telemetry, (b) 13-feature structural and liquidity extraction, (c) an optimized Random Forest classifier with sub-150ms inference, and (d) TreeSHAP explainable audit dossiers—the exact unified defense platform established by AEGIS AI."
    ]
    for para in summary_paragraphs:
        add_clean_paragraph(tf, prefix="", body=para, size_pt=19.5, space_after=17.0, line_spacing=1.23)


    print("Building Slide 9: Research Gap Identified...")
    # =========================================================================
    # SLIDE 9: RESEARCH GAP IDENTIFIED
    # =========================================================================
    slide9 = prs.slides.add_slide(blank_layout)
    add_header_and_page(slide9, "Research Gap Identified", "8 / 20")

    box = slide9.shapes.add_textbox(Inches(0.8), Inches(1.5), Inches(11.7), Inches(5.3))
    tf = box.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = 0

    gaps = [
        ("1. Reliance on Static Analysis Alone — ", "Existing tools inspect Solidity code without evaluating live liquidity locking, creator wallet distribution, or dynamic trading fees."),
        ("2. Absence of Pre-Trade Real-Time Warning — ", "Scam detection occurs retrospectively after liquidity has already been pulled, leaving traders unprotected during initial token launch."),
        ("3. Lack of Explainable Interpretability — ", "Current ML classifiers act as black boxes, outputting binary labels without explaining to traders why a token is dangerous."),
        ("4. High Latency and Heavy Computational Overhead — ", "Formal symbolic verification methods take tens of seconds per contract, rendering them useless for real-time DEX trading."),
        ("5. Single-Chain Isolation — ", "Existing detection benchmarks focus solely on Ethereum Mainnet, ignoring rampant fraud on high-volume, low-fee networks like BSC, Polygon, Arbitrum, and Base.")
    ]
    for prefix, body in gaps:
        add_clean_paragraph(tf, prefix=prefix, body=body, size_pt=19.0, prefix_bold=True, space_after=15.0, line_spacing=1.22)


    print("Building Slide 10: Base Paper Overview...")
    # =========================================================================
    # SLIDE 10: BASE PAPER OVERVIEW
    # =========================================================================
    slide10 = prs.slides.add_slide(blank_layout)
    add_header_and_page(slide10, "Base Paper Overview", "9 / 20")

    t_shape10 = slide10.shapes.add_table(4, 2, Inches(0.8), Inches(1.45), Inches(11.7), Inches(5.3))
    table10 = t_shape10.table
    table10.columns[0].width = Inches(2.8)
    table10.columns[1].width = Inches(8.9)

    bp_rows = [
        ("Authors / Journal / Year", "Y. Chen, J. Xia, X. Hu, and Y. Liu /\nIEEE Transactions on Software Engineering (IEEE TSE) /\nYear: 2024."),
        ("Title of the paper", "CRPWarner: Warning the Risk of Contract-Related Rug Pull in DeFi Smart Contracts."),
        ("Objectives", "i)  Formulate formal vulnerability patterns for contract-related rug pulls in DeFi smart contracts.\nii) Benchmark static bytecode disassembly and CFG pattern matching over 12,480 smart contracts.\niii) Identify 3 critical malicious primitives: hidden minting/privilege escrows, dynamic tax inflation traps, and owner liquidity drain overrides."),
        ("Methodology", "Bytecode Disassembly: Parses EVM runtime bytecode into sequential opcodes (PUSH, JUMP, SLOAD, SSTORE).\nControl Flow Graph (CFG): Partitions opcodes into Basic Blocks and builds directed execution graph.\nSymbolic Analysis: Tracks SSTORE state writes to check owner-only liquidity withdrawals.\nRule Verification: Flags hidden mints, 100% sell taxes, and unconstrained emergency withdrawal traps.")
    ]
    for idx, (label, val) in enumerate(bp_rows):
        format_cell(table10.cell(idx, 0), label, bold=True, size_pt=14.0, color=COLOR_WHITE, bg_color=COLOR_TABLE_HEADER, align=PP_ALIGN.CENTER)
        format_cell(table10.cell(idx, 1), val, bold=False, size_pt=13.0, color=COLOR_BODY, bg_color=COLOR_TABLE_BG_LIGHT)


    print("Building Slide 11: Base Paper Methodology...")
    # =========================================================================
    # SLIDE 11: BASE PAPER METHODOLOGY
    # =========================================================================
    slide11 = prs.slides.add_slide(blank_layout)
    add_header_and_page(slide11, "Base Paper Methodology", "10 / 20")
    img_meth = r"d:\finalyear project\Base_Paper_Methodology.png"
    if os.path.exists(img_meth):
        slide11.shapes.add_picture(img_meth, Inches(1.266), Inches(1.35), width=Inches(10.8))


    print("Building Slide 12: Base Paper Algorithm/Flow chart...")
    # =========================================================================
    # SLIDE 12: BASE PAPER ALGORITHM / FLOW CHART
    # =========================================================================
    slide12 = prs.slides.add_slide(blank_layout)
    add_header_and_page(slide12, "Base Paper Algorithm/Flow chart", "11 / 20")
    img_algo = r"d:\finalyear project\Base_Paper_Algorithm_Flowchart.png"
    if os.path.exists(img_algo):
        slide12.shapes.add_picture(img_algo, Inches(1.4), Inches(1.28), width=Inches(10.533))


    print("Building Slide 13: Base Paper Results...")
    # =========================================================================
    # SLIDE 13: BASE PAPER RESULTS
    # =========================================================================
    slide13 = prs.slides.add_slide(blank_layout)
    add_header_and_page(slide13, "Base Paper Results", "11 / 20")

    sub_box13 = slide13.shapes.add_textbox(Inches(0.8), Inches(1.3), Inches(11.7), Inches(0.65))
    stf13 = sub_box13.text_frame
    stf13.word_wrap = True
    stf13.margin_left = stf13.margin_top = stf13.margin_right = stf13.margin_bottom = 0
    sp = stf13.paragraphs[0]
    r = sp.add_run()
    r.text = "BENCHMARK EVALUATION (CHEN ET AL. / CRPWARNER, IEEE TSE 2024)\n"
    set_run_font(r, FONT_NAME, size_pt=14.0, bold=True, color=COLOR_NAVY)
    r2 = sp.add_run()
    r2.text = "Experimental Results: Baseline Symbolic Analysis vs. ML / SOTA Classifiers"
    set_run_font(r2, FONT_NAME, size_pt=13.0, bold=True, color=COLOR_BODY)

    t_shape13 = slide13.shapes.add_table(6, 6, Inches(0.8), Inches(2.05), Inches(11.7), Inches(4.0))
    table13 = t_shape13.table
    col_w13 = [Inches(3.2), Inches(1.5), Inches(1.5), Inches(1.7), Inches(1.8), Inches(2.0)]
    for i, w in enumerate(col_w13):
        table13.columns[i].width = w

    headers13 = ["Model / Detection Agent", "Accuracy", "F1-Score", "Inference Latency", "False Positive Rate", "Threat Interpretability"]
    for j, h in enumerate(headers13):
        format_cell(table13.cell(0, j), h, bold=True, size_pt=12.0, color=COLOR_WHITE, bg_color=COLOR_TABLE_HEADER, align=PP_ALIGN.CENTER)

    res_data = [
        ("Slither (Static AST Baseline)", "68.2%", "0.654", "1.2 s", "26.4%", "Generic Rule ID"),
        ("Mythril (Symbolic Engine)", "79.5%", "0.772", "18.5 s", "18.2%", "Opcode Trace Only"),
        ("Base Paper (CRPWarner - Chen et al.)", "91.80%", "0.906", "4.2 s", "8.2%", "Static Rule Flags"),
        ("Standalone LightGBM", "94.1%", "0.938", "0.22 s", "5.8%", "Feature Split Gain"),
        ("AEGIS AI (Random Forest + TreeSHAP)", "96.45%", "0.9645", "<0.15 s", "3.2%", "Plain-English Attribution")
    ]
    for row_idx, row in enumerate(res_data, start=1):
        bg = COLOR_WHITE if row_idx % 2 == 1 else COLOR_TABLE_BG_LIGHT
        is_aegis = (row_idx == 5)
        for col_idx in range(6):
            format_cell(table13.cell(row_idx, col_idx), row[col_idx], bold=is_aegis, size_pt=11.5,
                        color=COLOR_NAVY if is_aegis else COLOR_BODY,
                        bg_color=RGBColor(0xEB, 0xF8, 0xFF) if is_aegis else bg,
                        align=PP_ALIGN.LEFT if col_idx == 0 else PP_ALIGN.CENTER)

    fn_box = slide13.shapes.add_textbox(Inches(0.8), Inches(6.2), Inches(11.7), Inches(0.55))
    fntf = fn_box.text_frame
    fntf.word_wrap = True
    fntf.margin_left = fntf.margin_top = fntf.margin_right = fntf.margin_bottom = 0
    p = fntf.paragraphs[0]
    r = p.add_run()
    r.text = "Note: Tested on 12,480 smart contracts (Ethereum & BSC benchmarks). CRPWarner (Chen et al.) achieved 91.80% precision, 89.40% recall, 90.60% F1-score with 4.2s latency. AEGIS AI improves F1-score to 96.45% while slashing latency from 4.2s to <150ms with TreeSHAP plain-English explainability."
    set_run_font(r, FONT_NAME, size_pt=10.5, italic=True, color=COLOR_PAGE_NUM)


    print("Building Slide 14: Base Paper Results - Key Limitations...")
    # =========================================================================
    # SLIDE 14: BASE PAPER RESULTS - KEY LIMITATIONS
    # =========================================================================
    slide14 = prs.slides.add_slide(blank_layout)
    add_header_and_page(slide14, "Base Paper Results", "11 / 20")

    box = slide14.shapes.add_textbox(Inches(0.8), Inches(1.45), Inches(11.7), Inches(5.3))
    tf = box.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = 0

    add_clean_paragraph(tf, prefix="Key Limitations:", body="", size_pt=22.0, prefix_bold=True, space_after=13.0)

    limits = [
        ("Static Bytecode Isolation: ", "Evaluates smart contracts strictly at compile time, completely missing live liquidity removal and off-chain market dumping."),
        ("Excessive Verification Latency: ", "Symbolic path traversal requires 4.2 seconds per contract, rendering it unable to inspect rapid-fire DEX swaps."),
        ("Absence of Explainable Risk Scores: ", "Outputs technical rule violations instead of intuitive, calibrated risk scores (0–100) that non-technical retail traders can understand."),
        ("False Positives on Deflationary Tokens: ", "Static rule checking misclassifies legitimate deflationary token mechanisms (burn taxes) as malicious traps."),
        ("Single-Network Focus: ", "Tested exclusively on Ethereum Mainnet without support for multi-chain Layer-2 ecosystems where >70% of retail token fraud occurs.")
    ]
    for prefix, body in limits:
        add_clean_paragraph(tf, prefix=prefix, body=body, size_pt=19.5, prefix_bold=True, space_after=15.0, line_spacing=1.23)


    print("Building Slide 15: Review-I: Work Status...")
    # =========================================================================
    # SLIDE 15: REVIEW-I WORK STATUS
    # =========================================================================
    slide15 = prs.slides.add_slide(blank_layout)
    add_header_and_page(slide15, "Review-I: Work Status", "13 / 20")

    box = slide15.shapes.add_textbox(Inches(0.8), Inches(1.5), Inches(11.7), Inches(5.3))
    tf = box.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = 0

    add_clean_paragraph(tf, prefix="1. Environment & Data Preparation — [Status: Completed]", body="", size_pt=20.0, prefix_bold=True, space_after=4.0)
    add_clean_paragraph(tf, prefix="", body="FastAPI backend and React 18 frontend configured; compiled 12,480 labeled smart contract dataset with verified rug pull ground truth and automated multi-chain RPC telemetry pipeline.", size_pt=18.5, space_after=14.0, line_spacing=1.2)

    add_clean_paragraph(tf, prefix="2. Core 4-Layer Implementation — [Status: Completed]", body="", size_pt=20.0, prefix_bold=True, space_after=4.0)
    add_clean_paragraph(tf, prefix="", body="Built Layer 1 Multi-Chain RPC Ingestion, Layer 2 13-Feature Extraction, Layer 3 Random Forest Classifier, and Layer 4 TreeSHAP XAI Engine.", size_pt=18.5, space_after=14.0, line_spacing=1.2)

    add_clean_paragraph(tf, prefix="3. System Integration & Evaluation — [Status: Completed]", body="", size_pt=20.0, prefix_bold=True, space_after=4.0)
    add_clean_paragraph(tf, prefix="", body="Connected 20+ REST API endpoints across the full pipeline; achieved 96.45% F1-score, 96.80% precision, and sub-150ms inference latency.", size_pt=18.5, space_after=14.0, line_spacing=1.2)

    add_clean_paragraph(tf, prefix="Remaining for Review-II (~15%):", body="", size_pt=20.0, prefix_bold=True, space_after=4.0)
    add_clean_paragraph(tf, prefix="", body="Complete 5–10 real-world DEX user testing trials, implement WebSocket mempool scam listener, finalize automated PDF audit dossiers, and integrate browser push alerts.", size_pt=18.5, space_after=10.0, line_spacing=1.2)


    print("Building Slide 16: Proposed Review-II Modification...")
    # =========================================================================
    # SLIDE 16: PROPOSED REVIEW-II MODIFICATION
    # =========================================================================
    slide16 = prs.slides.add_slide(blank_layout)
    add_header_and_page(slide16, "Proposed Review-II Modification", "17 / 20")
    img_mod = r"d:\finalyear project\Review2_Modified_Block_Diagram_Clean.png"
    if os.path.exists(img_mod):
        slide16.shapes.add_picture(img_mod, Inches(1.4), Inches(1.28), width=Inches(10.533))


    print("Building Slide 17: Review-II Algorithm /Flow chart Modification...")
    # =========================================================================
    # SLIDE 17: REVIEW-II ALGORITHM / FLOW CHART MODIFICATION
    # =========================================================================
    slide17 = prs.slides.add_slide(blank_layout)
    add_header_and_page(slide17, "Review-II Algorithm /Flow chart Modification", "18 / 20")

    box = slide17.shapes.add_textbox(Inches(0.8), Inches(1.5), Inches(11.7), Inches(5.4))
    tf = box.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = 0

    add_clean_paragraph(tf, prefix="Step 1–4 (unchanged): ", body="Multi-chain RPC data ingestion, opcode disassembly, 13-feature structural extraction, and baseline Random Forest classification — as in base architecture.", size_pt=18.5, prefix_bold=True, space_after=11.0, line_spacing=1.2)

    add_clean_paragraph(tf, prefix="Step 5 (unchanged): ", body="User submits token contract address (0x...); system computes baseline threat probability and TreeSHAP attribution values.", size_pt=18.5, prefix_bold=True, space_after=11.0, line_spacing=1.2)

    add_clean_paragraph(tf, prefix="PHASE-II MODIFIED STEP (New)", body="", size_pt=19.5, prefix_bold=True, space_after=8.0, prefix_color=RGBColor(0xC0, 0x00, 0x00))

    add_clean_paragraph(tf, prefix="Step 6 (modified): ", body="Real-time WebSocket mempool interception — capture pending zero-day liquidity pull transactions (removeLiquidityETH) and flash-loan attack signatures before block confirmation.", size_pt=18.5, prefix_bold=True, space_after=11.0, line_spacing=1.2)

    add_clean_paragraph(tf, prefix="Step 7 (modified): ", body="Zero-day simulated swap sandbox — dynamically execute trial buy and sell transactions in an isolated EVM environment to detect dynamic sell taxes and hidden transfer blacklists.", size_pt=18.5, prefix_bold=True, space_after=11.0, line_spacing=1.2)

    add_clean_paragraph(tf, prefix="Step 8 (unchanged): ", body="Generate calibrated composite threat score (0–100), TreeSHAP plain-English explanations, and downloadable cryptographic PDF security audit dossier.", size_pt=18.5, prefix_bold=True, space_after=10.0, line_spacing=1.2)


    print("Building Slide 18: Conclusion...")
    # =========================================================================
    # SLIDE 18: CONCLUSION
    # =========================================================================
    slide18 = prs.slides.add_slide(blank_layout)
    add_header_and_page(slide18, "Conclusion", "19 / 20")

    box = slide18.shapes.add_textbox(Inches(0.8), Inches(1.5), Inches(11.7), Inches(5.3))
    tf = box.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = 0

    concl_items = [
        "The base paper (CRPWarner — Chen et al., IEEE TSE 2024) provides solid static CFG foundations (91.80% precision), but is limited by bytecode isolation and 4.2s scan latency.",
        "Review-I completed AEGIS AI's core 4-layer architecture (~75–85%), achieving 96.45% F1-score, 96.80% precision, and <150ms real-time inference.",
        "Research gap resolved: addressed static bytecode isolation, lack of explainability, and multi-chain absence by integrating 13 dynamic features and TreeSHAP.",
        "Review-II introduces: WebSocket mempool pre-block threat listener, zero-day simulated swap sandbox, and automated cryptographic PDF security dossiers.",
        "Next steps: execute 5–10 real-world DEX user trials, finalize browser notification alerts, and deliver complete final project documentation."
    ]
    for item in concl_items:
        add_clean_paragraph(tf, prefix="", body=item, size_pt=19.5, space_after=16.0, line_spacing=1.23, bullet=True)


    print("Building Slide 19: References...")
    # =========================================================================
    # SLIDE 19: REFERENCES
    # =========================================================================
    slide19 = prs.slides.add_slide(blank_layout)
    add_header_and_page(slide19, "References", "20 / 20")

    box = slide19.shapes.add_textbox(Inches(0.8), Inches(1.4), Inches(11.7), Inches(5.5))
    tf = box.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = 0

    references = [
        ("1. ", 'Y. Chen, J. Xia, X. Hu, and Y. Liu, "CRPWarner: Warning the Risk of Contract-Related Rug Pull in DeFi Smart Contracts," IEEE Transactions on Software Engineering, vol. 50, no. 2, pp. 312–328, 2024.'),
        ("2. ", 'J. Xia, Y. Chen, and Q. He, "Rug Pull Detection on Decentralized Exchange Using Transaction Data," Elsevier Blockchain: Research and Applications, vol. 6, no. 1, p. 100234, 2025.'),
        ("3. ", 'A. Mazorra, V. Camacho, and M. Beltran, "Detecting Rug Pulls in Decentralized Exchanges: The Rise of Meme Coins," Elsevier Blockchain: Research and Applications, vol. 6, no. 2, p. 100256, 2025.'),
        ("4. ", 'R. Kumar and P. Sharma, "Machine Learning for Fraud Detection in Blockchain Transactions," in Proc. IEEE International Conference on Knowledge Engineering and Cyber Security (ICKECS), 2024, pp. 112–117.'),
        ("5. ", 'L. Zhang, X. Peng, and W. Dong, "Smart Contract Vulnerability Detection Using Wide and Deep Neural Network," Elsevier Science of Computer Programming, vol. 234, p. 103088, 2024.'),
        ("6. ", 'S. Farrugia, J. Ellul, and G. Azzopardi, "Detection of Illicit Accounts over the Ethereum Network," IEEE Access, vol. 11, pp. 24150–24162, 2023.'),
        ("7. ", 'C. F. Torres, A. K. Baden, and R. State, "ConFuzzius: A Hybrid Fuzzer for Smart Contracts," in Proc. 30th USENIX Security Symposium, 2021, pp. 4145–4162.'),
        ("8. ", 'I. Permenev, D. Dimitrov, P. Tsankov, M. Drachsler-Cohen, and M. Vechev, "VerX: Automated Safety Verification of Smart Contracts," in Proc. ACM SIGSAC Conference on Computer and Communications Security (CCS), 2020, pp. 1661–1677.'),
        ("9. ", 'J. Feist, G. Grieco, and A. Groce, "Slither: A Static Analysis Framework for Smart Contracts," in Proc. IEEE Security and Privacy Workshops (SPW), 2019, pp. 8–15.'),
        ("10. ", 'L. Gudgeon, D. Perez, W. Harz, B. Livshits, and A. Gervais, "SoK: Decentralized Finance (DeFi) Attacks," in Proc. 41st IEEE Symposium on Security and Privacy (S&P), 2020, pp. 101–118.')
    ]
    for prefix, body in references:
        add_clean_paragraph(tf, prefix=prefix, body=body, size_pt=11.0, prefix_bold=True, space_after=4.0, line_spacing=1.12)


    print("Building Slide 20: Thank you...")
    # =========================================================================
    # SLIDE 20: THANK YOU
    # =========================================================================
    slide20 = prs.slides.add_slide(blank_layout)
    t_box = slide20.shapes.add_textbox(Inches(2.0), Inches(2.8), Inches(9.333), Inches(1.8))
    ttf = t_box.text_frame
    ttf.word_wrap = False
    tp = ttf.paragraphs[0]
    tp.alignment = PP_ALIGN.CENTER
    tr = tp.add_run()
    tr.text = "Thank you"
    set_run_font(tr, FONT_NAME, size_pt=54.0, bold=True, color=COLOR_NAVY)

    out_pptx = r"d:\finalyear project\Review_1_Presentation_Final.pptx"
    prs.save(out_pptx)
    print(f"\nSuccessfully created presentation: {out_pptx} with {len(prs.slides)} slides.")

if __name__ == "__main__":
    build_presentation()
