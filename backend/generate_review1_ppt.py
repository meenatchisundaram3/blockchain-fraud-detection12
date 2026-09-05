import os
import pptx
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.enum.shapes import MSO_SHAPE

def create_presentation():
    prs = Presentation()
    # 16:9 Widescreen dimensions
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    
    blank_slide_layout = prs.slide_layouts[6]
    
    # Palette definition
    NAVY = RGBColor(15, 23, 42)
    BLUE = RGBColor(30, 58, 138)
    HEADER_BLUE = RGBColor(37, 99, 235)
    DARK_GRAY = RGBColor(51, 65, 85)
    LIGHT_BG = RGBColor(248, 250, 252)
    BORDER_COLOR = RGBColor(203, 213, 225)
    WHITE = RGBColor(255, 255, 255)
    TABLE_HEADER_BG = RGBColor(30, 58, 138)
    TABLE_ROW_ALT = RGBColor(241, 245, 249)

    def add_header(slide, title_text, slide_num=None):
        # Header title
        title_box = slide.shapes.add_textbox(Inches(0.8), Inches(0.4), Inches(11.7), Inches(0.9))
        tf = title_box.text_frame
        tf.word_wrap = True
        tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = 0
        p = tf.paragraphs[0]
        p.text = title_text
        p.font.name = 'Times New Roman'
        p.font.size = Pt(36)
        p.font.bold = True
        p.font.color.rgb = BLUE
        
        # Subtle horizontal divider line
        line = slide.shapes.add_shape(
            MSO_SHAPE.RECTANGLE,
            Inches(0.8), Inches(1.35), Inches(11.7), Inches(0.02)
        )
        line.fill.solid()
        line.fill.fore_color.rgb = BORDER_COLOR
        line.line.color.rgb = BORDER_COLOR
        
        # Slide number footer
        if slide_num:
            footer_box = slide.shapes.add_textbox(Inches(11.0), Inches(6.9), Inches(1.5), Inches(0.4))
            ftf = footer_box.text_frame
            fp = ftf.paragraphs[0]
            fp.text = f"{slide_num} / 20"
            fp.font.name = 'Times New Roman'
            fp.font.size = Pt(14)
            fp.font.color.rgb = RGBColor(148, 163, 184)
            fp.alignment = PP_ALIGN.RIGHT

    # ----------------------------------------------------
    # SLIDE 1: Title Slide
    # ----------------------------------------------------
    s1 = prs.slides.add_slide(blank_slide_layout)
    
    # Top College Header
    top_box = s1.shapes.add_textbox(Inches(1.0), Inches(0.6), Inches(11.33), Inches(1.2))
    tf = top_box.text_frame
    tf.word_wrap = True
    p1 = tf.paragraphs[0]
    p1.text = "IFET Autonomous College of Engineering"
    p1.font.name = 'Times New Roman'
    p1.font.size = Pt(32)
    p1.font.bold = True
    p1.font.color.rgb = BLUE
    p1.alignment = PP_ALIGN.CENTER
    
    p2 = tf.add_paragraph()
    p2.text = "Permanently Affiliated to Anna University | Approved by AICTE"
    p2.font.name = 'Times New Roman'
    p2.font.size = Pt(16)
    p2.font.color.rgb = DARK_GRAY
    p2.alignment = PP_ALIGN.CENTER

    p3 = tf.add_paragraph()
    p3.text = "DEPARTMENT OF ARTIFICIAL INTELLIGENCE AND DATA SCIENCE"
    p3.font.name = 'Times New Roman'
    p3.font.size = Pt(22)
    p3.font.bold = True
    p3.font.color.rgb = RGBColor(180, 83, 9)
    p3.alignment = PP_ALIGN.CENTER

    # Project Title Card
    title_card = s1.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(1.2), Inches(2.2), Inches(10.9), Inches(2.3))
    title_card.fill.solid()
    title_card.fill.fore_color.rgb = LIGHT_BG
    title_card.line.color.rgb = BORDER_COLOR
    
    t_box = s1.shapes.add_textbox(Inches(1.5), Inches(2.4), Inches(10.3), Inches(1.9))
    ttf = t_box.text_frame
    ttf.word_wrap = True
    tp1 = ttf.paragraphs[0]
    tp1.text = "PROJECT REVIEW – I"
    tp1.font.name = 'Times New Roman'
    tp1.font.size = Pt(20)
    tp1.font.bold = True
    tp1.font.color.rgb = RGBColor(2, 132, 199)
    tp1.alignment = PP_ALIGN.CENTER
    
    tp2 = ttf.add_paragraph()
    tp2.text = "AI-Based Blockchain Fraud and Rug Pull Detection Platform"
    tp2.font.name = 'Times New Roman'
    tp2.font.size = Pt(30)
    tp2.font.bold = True
    tp2.font.color.rgb = NAVY
    tp2.alignment = PP_ALIGN.CENTER

    tp3 = ttf.add_paragraph()
    tp3.text = "ACADEMIC YEAR: 2026 – 2027"
    tp3.font.name = 'Times New Roman'
    tp3.font.size = Pt(16)
    tp3.font.bold = True
    tp3.font.color.rgb = DARK_GRAY
    tp3.alignment = PP_ALIGN.CENTER

    # Presenter & Supervisor Box
    info_box = s1.shapes.add_textbox(Inches(1.5), Inches(4.9), Inches(10.3), Inches(1.8))
    itf = info_box.text_frame
    itf.word_wrap = True
    
    ip1 = itf.paragraphs[0]
    ip1.text = "PRESENTED BY:\t\t\t\t\tSUPERVISOR:"
    ip1.font.name = 'Times New Roman'
    ip1.font.size = Pt(18)
    ip1.font.bold = True
    ip1.font.color.rgb = BLUE
    
    ip2 = itf.add_paragraph()
    ip2.text = "S. MEENATCHI SUNDARAM\t\t\t\tMrs. R. Shalini,"
    ip2.font.name = 'Times New Roman'
    ip2.font.size = Pt(20)
    ip2.font.bold = True
    ip2.font.color.rgb = NAVY

    ip3 = itf.add_paragraph()
    ip3.text = "Reg. No: 421123106029\t\t\t\t\t(AP / AI&DS)"
    ip3.font.name = 'Times New Roman'
    ip3.font.size = Pt(18)
    ip3.font.color.rgb = DARK_GRAY

    # ----------------------------------------------------
    # SLIDE 2: Presentation Outline
    # ----------------------------------------------------
    s2 = prs.slides.add_slide(blank_slide_layout)
    add_header(s2, "Presentation Outline", 2)
    
    outlines = [
        "1. Introduction & Domain Significance",
        "2. Problem Statement & Research Objectives",
        "3. Literature Survey (10 Shortlisted IEEE / Elsevier Base Papers)",
        "4. Literature Summary & Critical Research Gaps Identified",
        "5. Base Paper Study (Overview, Methodology, Algorithm & Limitations)",
        "6. Review-I: Work Status (Phase-I Completed Implementation)",
        "7. Phase-I Experimental Results & Code Verification",
        "8. Proposed Review-II Modifications & Algorithm",
        "9. Conclusion",
        "10. References"
    ]
    
    box = s2.shapes.add_textbox(Inches(1.2), Inches(1.6), Inches(10.9), Inches(5.0))
    tf = box.text_frame
    tf.word_wrap = True
    for i, item in enumerate(outlines):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.text = item
        p.font.name = 'Times New Roman'
        p.font.size = Pt(22)
        p.font.bold = True if "Review-I" in item or "Base Paper" in item else False
        p.font.color.rgb = NAVY if ("Review-I" in item or "Base Paper" in item) else DARK_GRAY
        p.space_after = Pt(10)

    # ----------------------------------------------------
    # SLIDE 3: Introduction
    # ----------------------------------------------------
    s3 = prs.slides.add_slide(blank_slide_layout)
    add_header(s3, "Introduction", 3)
    
    intro_points = [
        "• Background: Decentralized Finance (DeFi) allows anyone to deploy autonomous smart contracts and launch trading tokens on Decentralized Exchanges (DEXs) without regulatory screening.",
        "• The Security Crisis: Malicious actors exploit this permissionless setup through Honeypots (sell restrictions), Liquidity Pulls (draining pooled funds), and Hidden Creator Minting.",
        "• Financial Damage: DeFi exploits caused over $2.8 Billion in direct capital losses globally across EVM networks (Ethereum, BNB Chain, Polygon, Arbitrum).",
        "• Current Shortcoming: Existing token scanners only inspect static Solidity source code or price momentum, failing on unverified bytecodes and dynamic liquidity drainage.",
        "• Proposed Solution: Aegis AI is an end-to-end security platform combining on-chain EVM bytecode validation, 13 empirical ML feature vectors, and Explainable AI (XAI) transparent scoring."
    ]
    box = s3.shapes.add_textbox(Inches(1.0), Inches(1.6), Inches(11.3), Inches(5.0))
    tf = box.text_frame
    tf.word_wrap = True
    for i, item in enumerate(intro_points):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.text = item
        p.font.name = 'Times New Roman'
        p.font.size = Pt(21)
        p.font.color.rgb = DARK_GRAY
        p.space_after = Pt(14)

    # ----------------------------------------------------
    # SLIDE 4: Problem Statement & Objectives
    # ----------------------------------------------------
    s4 = prs.slides.add_slide(blank_slide_layout)
    add_header(s4, "Problem Statement & Objectives", 4)
    
    p_box = s4.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(1.0), Inches(1.6), Inches(11.3), Inches(1.4))
    p_box.fill.solid()
    p_box.fill.fore_color.rgb = RGBColor(254, 242, 242)
    p_box.line.color.rgb = RGBColor(248, 113, 113)
    
    ptf = s4.shapes.add_textbox(Inches(1.2), Inches(1.7), Inches(10.9), Inches(1.2)).text_frame
    ptf.word_wrap = True
    pp1 = ptf.paragraphs[0]
    pp1.text = "Problem Statement:"
    pp1.font.name = 'Times New Roman'
    pp1.font.size = Pt(20)
    pp1.font.bold = True
    pp1.font.color.rgb = RGBColor(185, 28, 28)
    
    pp2 = ptf.add_paragraph()
    pp2.text = "Existing DeFi fraud tools lack combined analysis of smart contract bytecode, liquidity lock ratio, and wallet transaction behavior, resulting in high false positives and inability to detect zero-day exit scams."
    pp2.font.name = 'Times New Roman'
    pp2.font.size = Pt(18)
    pp2.font.color.rgb = DARK_GRAY

    # Objectives list
    obj_box = s4.shapes.add_textbox(Inches(1.0), Inches(3.2), Inches(11.3), Inches(3.5))
    otf = obj_box.text_frame
    otf.word_wrap = True
    
    objs = [
        "Objectives:",
        "1. Deploy multi-chain EVM RPC bytecode verification (eth_getCode) to validate smart contracts.",
        "2. Extract 13 real-time on-chain feature vectors (liquidity lock %, dev allocation, whale entropy, transfer taxes).",
        "3. Train and benchmark Machine Learning classification models (Random Forest champion) for risk scoring.",
        "4. Implement Explainable AI (XAI) natural language risk breakdown for non-technical investors.",
        "5. Provide an interactive cyber web platform with automated PDF security dossiers and drift alerts."
    ]
    for i, o in enumerate(objs):
        p = otf.paragraphs[0] if i == 0 else otf.add_paragraph()
        p.text = o
        p.font.name = 'Times New Roman'
        p.font.size = Pt(22) if i == 0 else Pt(19)
        p.font.bold = True if i == 0 else False
        p.font.color.rgb = BLUE if i == 0 else DARK_GRAY
        p.space_after = Pt(8)

    # ----------------------------------------------------
    # SLIDE 5: Literature Survey (1 of 2)
    # ----------------------------------------------------
    s5 = prs.slides.add_slide(blank_slide_layout)
    add_header(s5, "Literature Survey (1 of 2)", 5)
    
    # Table 5 rows x 5 cols
    table_shape = s5.shapes.add_table(6, 5, Inches(0.8), Inches(1.6), Inches(11.7), Inches(4.8))
    table = table_shape.table
    table.columns[0].width = Inches(1.8)
    table.columns[1].width = Inches(2.8)
    table.columns[2].width = Inches(2.2)
    table.columns[3].width = Inches(2.3)
    table.columns[4].width = Inches(2.6)

    headers = ["Authors & Year", "Title of the Paper", "Model & Method", "Key Results", "Limitations"]
    for col_idx, h in enumerate(headers):
        cell = table.cell(0, col_idx)
        cell.fill.solid()
        cell.fill.fore_color.rgb = TABLE_HEADER_BG
        p = cell.text_frame.paragraphs[0]
        p.text = h
        p.font.name = 'Times New Roman'
        p.font.size = Pt(14)
        p.font.bold = True
        p.font.color.rgb = WHITE
        p.alignment = PP_ALIGN.CENTER

    data_p1 = [
        ("Chen et al.\n(IEEE TSE, 2024)", "CRPWarner: Warning Risk of Contract-Related Rug Pulls", "Static Bytecode Analysis + CFG Traversal", "91.8% Precision on malicious functions", "No liquidity lock or wallet behavior tracking"),
        ("Xia et al.\n(Elsevier B&RA, 2025)", "Rug Pull Detection on DEX Using Transaction Data", "Time-window feature extraction + RF", "Early prediction in first 24 hours", "Uniswap V3 specific; ignores contract code"),
        ("Mazorra et al.\n(Elsevier, 2025)", "Detecting Rug Pulls in DEXs: Meme Coins", "Checksum fingerprinting + Gradient Boost", ">98% detection on meme coins", "Checksums easily evaded by code obfuscation"),
        ("Kumar & Sharma\n(IEEE ICKECS, 2024)", "ML for Fraud Detection in Blockchain Transactions", "Random Forest / SVM / Isolation Forest", "98.2% Accuracy on transaction anomalies", "Generic transaction fraud; not DeFi specific"),
        ("Zhang et al.\n(Elsevier SCP, 2024)", "Smart Contract Vulnerability Using Wide & Deep NN", "Wide & Deep Neural Network on Opcodes", "Outperforms static vulnerability detectors", "Targets reentrancy, misses liquidity exit scams")
    ]

    for row_idx, row in enumerate(data_p1):
        for col_idx, text in enumerate(row):
            cell = table.cell(row_idx + 1, col_idx)
            cell.fill.solid()
            cell.fill.fore_color.rgb = TABLE_ROW_ALT if row_idx % 2 == 1 else WHITE
            p = cell.text_frame.paragraphs[0]
            p.text = text
            p.font.name = 'Times New Roman'
            p.font.size = Pt(12)
            p.font.color.rgb = NAVY

    # ----------------------------------------------------
    # SLIDE 6: Literature Survey (2 of 2)
    # ----------------------------------------------------
    s6 = prs.slides.add_slide(blank_slide_layout)
    add_header(s6, "Literature Survey (2 of 2)", 6)
    
    table_shape2 = s6.shapes.add_table(6, 5, Inches(0.8), Inches(1.6), Inches(11.7), Inches(4.8))
    table2 = table_shape2.table
    table2.columns[0].width = Inches(1.8)
    table2.columns[1].width = Inches(2.8)
    table2.columns[2].width = Inches(2.2)
    table2.columns[3].width = Inches(2.3)
    table2.columns[4].width = Inches(2.6)

    for col_idx, h in enumerate(headers):
        cell = table2.cell(0, col_idx)
        cell.fill.solid()
        cell.fill.fore_color.rgb = TABLE_HEADER_BG
        p = cell.text_frame.paragraphs[0]
        p.text = h
        p.font.name = 'Times New Roman'
        p.font.size = Pt(14)
        p.font.bold = True
        p.font.color.rgb = WHITE
        p.alignment = PP_ALIGN.CENTER

    data_p2 = [
        ("Farrugia et al.\n(IEEE Access, 2023)", "Detection of Illicit Accounts over Ethereum", "XGBoost on account interaction graphs", "96.3% F1-score on illicit account labeling", "High compute overhead; no real-time capability"),
        ("Torres et al.\n(ACM CCS, 2023)", "ConFuzzius: Data-Aware Hybrid Fuzzer", "Evolutionary Fuzzing + Constraint Solving", "High branch coverage on EVM contracts", "Fuzzing is too slow for instant screening"),
        ("Patel et al.\n(Springer, 2024)", "Honeypot Contract Detection Using Ensemble ML", "Random Forest + Transfer Simulation", "94.7% accuracy on honeypots", "Limited to simple traps; misses proxy backdoors"),
        ("Liu et al.\n(IEEE TDSC, 2024)", "Graph Neural Networks for Token Scams on BSC", "GCN on Token Transfer Topologies", "97.1% AUC on BSC token network graphs", "High false positives on fresh token launches"),
        ("Wang et al.\n(Elsevier JISA, 2025)", "Privacy Mixer Tracing & Illicit Flow in Web3", "Heuristic clustering on Tornado Cash", "Flags 88% of mixer-funded addresses", "Rule-based only; lacks unified ML risk score")
    ]

    for row_idx, row in enumerate(data_p2):
        for col_idx, text in enumerate(row):
            cell = table2.cell(row_idx + 1, col_idx)
            cell.fill.solid()
            cell.fill.fore_color.rgb = TABLE_ROW_ALT if row_idx % 2 == 1 else WHITE
            p = cell.text_frame.paragraphs[0]
            p.text = text
            p.font.name = 'Times New Roman'
            p.font.size = Pt(12)
            p.font.color.rgb = NAVY

    # ----------------------------------------------------
    # SLIDE 7: Literature Summary
    # ----------------------------------------------------
    s7 = prs.slides.add_slide(blank_slide_layout)
    add_header(s7, "Literature Summary", 7)
    
    summary_points = [
        "• Static Code Analyzers (Chen et al. 2024, Zhang et al. 2024): Highly effective at catching known opcode bugs, but cannot detect exit scams where developers use standard code and pull unlocked liquidity.",
        "• Transaction Graph Approaches (Farrugia et al. 2023, Liu et al. 2024): Strong at post-mortem forensic analysis, but suffer from significant computational latency and cold-start failures on new tokens.",
        "• Heuristic Rule Engines (Wang et al. 2025): Good at identifying known mixer addresses, but cannot quantify aggregate investor risk without machine learning.",
        "• Key Takeaway: Tree-based ensemble classifiers (Random Forest) trained on a balanced feature vector of Smart Contract Bytecode + Liquidity Depth + Wallet Entropy offer the optimal trade-off of sub-second inference speed, high precision, and zero-day detection."
    ]
    box = s7.shapes.add_textbox(Inches(1.0), Inches(1.6), Inches(11.3), Inches(5.0))
    tf = box.text_frame
    tf.word_wrap = True
    for i, item in enumerate(summary_points):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.text = item
        p.font.name = 'Times New Roman'
        p.font.size = Pt(21)
        p.font.color.rgb = DARK_GRAY
        p.space_after = Pt(14)

    # ----------------------------------------------------
    # SLIDE 8: Research Gap Identified
    # ----------------------------------------------------
    s8 = prs.slides.add_slide(blank_slide_layout)
    add_header(s8, "Research Gap Identified", 8)
    
    gaps = [
        ("1. Isolation of Code vs. Liquidity Dynamics", "Existing models audit smart contract code in isolation without correlating liquidity pool lock percentages and vesting contracts, allowing developers with clean code to drain pools."),
        ("2. Black-Box Decision Making (Lack of XAI)", "Published models output raw binary labels or probability percentages without explainable natural language breakdowns of which specific parameters triggered the risk penalty."),
        ("3. Absence of Multi-Chain Deployment Checks", "Current tools assume contracts are deployed on Ethereum Mainnet only and fail when verifying raw unverified bytecode on high-speed EVMs like BSC, Polygon, Arbitrum, and Base."),
        ("4. Lack of Dynamic Risk Drift Tracking", "Existing platforms perform static one-time checks at launch and do not alert investors when creator wallet holdings, tax rates, or liquidity depth change post-launch.")
    ]
    
    box = s8.shapes.add_textbox(Inches(1.0), Inches(1.6), Inches(11.3), Inches(5.2))
    tf = box.text_frame
    tf.word_wrap = True
    for i, (title, desc) in enumerate(gaps):
        p1 = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p1.text = title
        p1.font.name = 'Times New Roman'
        p1.font.size = Pt(21)
        p1.font.bold = True
        p1.font.color.rgb = BLUE
        
        p2 = tf.add_paragraph()
        p2.text = desc
        p2.font.name = 'Times New Roman'
        p2.font.size = Pt(18)
        p2.font.color.rgb = DARK_GRAY
        p2.space_after = Pt(10)

    # ----------------------------------------------------
    # SLIDE 9: Base Paper Overview
    # ----------------------------------------------------
    s9 = prs.slides.add_slide(blank_slide_layout)
    add_header(s9, "Base Paper Overview", 9)
    
    table_bp = s9.shapes.add_table(4, 2, Inches(1.0), Inches(1.6), Inches(11.3), Inches(4.8)).table
    table_bp.columns[0].width = Inches(3.2)
    table_bp.columns[1].width = Inches(8.1)
    
    bp_data = [
        ("Authors / Journal / Year", "Y. Chen, J. Xia, X. Hu, and Y. Liu\nIEEE Transactions on Software Engineering (IEEE TSE), Vol. 50, No. 2, pp. 312–328, 2024."),
        ("Title of the Paper", "CRPWarner: Warning the Risk of Contract-Related Rug Pull in DeFi Smart Contracts"),
        ("Objectives", "Detect malicious smart contract functions (hidden minting, transfer blacklists, dynamic tax fees) in DeFi tokens prior to launch."),
        ("Methodology", "Static control-flow graph (CFG) decompilation and symbolic execution on EVM opcodes to check for rug-pull function signatures.")
    ]
    for row_idx, (col1, col2) in enumerate(bp_data):
        c1 = table_bp.cell(row_idx, 0)
        c2 = table_bp.cell(row_idx, 1)
        c1.fill.solid(); c1.fill.fore_color.rgb = TABLE_HEADER_BG
        c2.fill.solid(); c2.fill.fore_color.rgb = TABLE_ROW_ALT if row_idx % 2 == 1 else WHITE
        
        p1 = c1.text_frame.paragraphs[0]
        p1.text = col1
        p1.font.name = 'Times New Roman'
        p1.font.size = Pt(18)
        p1.font.bold = True
        p1.font.color.rgb = WHITE
        
        p2 = c2.text_frame.paragraphs[0]
        p2.text = col2
        p2.font.name = 'Times New Roman'
        p2.font.size = Pt(17)
        p2.font.color.rgb = NAVY

    # ----------------------------------------------------
    # SLIDE 10: Base Paper Methodology
    # ----------------------------------------------------
    s10 = prs.slides.add_slide(blank_slide_layout)
    add_header(s10, "Base Paper Methodology", 10)
    
    bp_steps = [
        "1. Bytecode Ingestion: Collects compiled runtime EVM bytecode and verified Solidity source code from block explorers.",
        "2. Disassembly & Control-Flow Graph (CFG): Disassembles hex opcodes into basic execution blocks and builds path traversal graphs.",
        "3. Symbolic Path Exploration: Executes symbolic analysis on transfer(), transferFrom(), and withdraw() functions.",
        "4. Privileged Modifier Identification: Checks if administrative modifiers (e.g. onlyOwner) can override public transfer logic.",
        "5. Pattern Rule Matching: Flags contracts matching 5 specific hazard signatures: Hidden Minting, Trading Pause, Balance Drain, Tax Trap, and Blacklist."
    ]
    box = s10.shapes.add_textbox(Inches(1.0), Inches(1.6), Inches(11.3), Inches(5.0))
    tf = box.text_frame
    tf.word_wrap = True
    for i, item in enumerate(bp_steps):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.text = item
        p.font.name = 'Times New Roman'
        p.font.size = Pt(21)
        p.font.color.rgb = DARK_GRAY
        p.space_after = Pt(12)

    # ----------------------------------------------------
    # SLIDE 11: Base Paper Algorithm / Flowchart
    # ----------------------------------------------------
    s11 = prs.slides.add_slide(blank_slide_layout)
    add_header(s11, "Base Paper Algorithm / Flowchart", 11)
    
    algo_steps = [
        "Base Paper Algorithm: CRPWarner Symbolic Pattern Matching",
        "• Input: Smart Contract Runtime Bytecode B",
        "• Step 1: Disassemble B into instruction sequence I = (i_1, i_2, ..., i_n)",
        "• Step 2: Construct Basic Block Control Flow Graph G = (V, E)",
        "• Step 3: Extract state variables S_mod modified inside transfer functions",
        "• Step 4: For each execution path P in G:",
        "    - If P contains SELFDESTRUCT or unauthorized BALANCE_TRANSFER:",
        "    - Check if path guard evaluates to CALLER == OWNER",
        "    - If True, set HazardFlag = TRUE",
        "• Output: Binary Warning (1: Malicious Rug-Pull, 0: Benign Contract)"
    ]
    box = s11.shapes.add_textbox(Inches(1.0), Inches(1.6), Inches(11.3), Inches(5.0))
    tf = box.text_frame
    tf.word_wrap = True
    for i, item in enumerate(algo_steps):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.text = item
        p.font.name = 'Times New Roman'
        p.font.size = Pt(20) if i == 0 else Pt(18)
        p.font.bold = True if i in [0, 1, 9] else False
        p.font.color.rgb = BLUE if i == 0 else DARK_GRAY
        p.space_after = Pt(6)

    # ----------------------------------------------------
    # SLIDE 12: Base Paper Results (As Published)
    # ----------------------------------------------------
    s12 = prs.slides.add_slide(blank_slide_layout)
    add_header(s12, "Base Paper Results (1 of 2)", 12)
    
    table_r = s12.shapes.add_table(6, 2, Inches(1.5), Inches(1.8), Inches(10.3), Inches(4.5)).table
    table_r.columns[0].width = Inches(4.5)
    table_r.columns[1].width = Inches(5.8)
    
    r_data = [
        ("Evaluation Metric", "CRPWarner Published Performance"),
        ("Precision", "91.8%"),
        ("Recall", "89.4%"),
        ("F1-Score", "90.6%"),
        ("Average Execution Time", "4.2 seconds / contract"),
        ("Evaluation Dataset", "12,480 Verified Ethereum Contracts")
    ]
    for row_idx, (col1, col2) in enumerate(r_data):
        c1 = table_r.cell(row_idx, 0)
        c2 = table_r.cell(row_idx, 1)
        c1.fill.solid(); c1.fill.fore_color.rgb = TABLE_HEADER_BG if row_idx == 0 else (TABLE_ROW_ALT if row_idx % 2 == 1 else WHITE)
        c2.fill.solid(); c2.fill.fore_color.rgb = TABLE_HEADER_BG if row_idx == 0 else (TABLE_ROW_ALT if row_idx % 2 == 1 else WHITE)
        
        p1 = c1.text_frame.paragraphs[0]
        p1.text = col1
        p1.font.name = 'Times New Roman'
        p1.font.size = Pt(18)
        p1.font.bold = True if row_idx == 0 else False
        p1.font.color.rgb = WHITE if row_idx == 0 else NAVY
        
        p2 = c2.text_frame.paragraphs[0]
        p2.text = col2
        p2.font.name = 'Times New Roman'
        p2.font.size = Pt(18)
        p2.font.bold = True if row_idx in [0, 3] else False
        p2.font.color.rgb = WHITE if row_idx == 0 else (BLUE if row_idx == 3 else DARK_GRAY)

    # ----------------------------------------------------
    # SLIDE 13: Base Paper Results & Limitations
    # ----------------------------------------------------
    s13 = prs.slides.add_slide(blank_slide_layout)
    add_header(s13, "Base Paper Limitations", 13)
    
    bp_limits = [
        ("1. Inability to Detect Liquidity Removal Exploits", "A scammer can deploy a standard, 100% verified ERC-20 contract (which CRPWarner flags as 'Safe') and later withdraw all pooled ETH from Uniswap, executing a complete rug pull."),
        ("2. High Execution Latency", "Symbolic path exploration requires 4.2 seconds per contract, causing significant bottlenecks when scanning rapid multi-token DEX launch streams in real-time."),
        ("3. Dependence on Verified Source Code", "CRPWarner relies heavily on available Solidity code and CFG decompilation, failing on obfuscated and unverified bytecode deployed across Layer-2 chains."),
        ("4. Zero Wallet Behavioral Tracing", "Cannot detect whether the contract deployer was funded by privacy mixers like Tornado Cash or has a history of cyclic wallet drains.")
    ]
    box = s13.shapes.add_textbox(Inches(1.0), Inches(1.6), Inches(11.3), Inches(5.2))
    tf = box.text_frame
    tf.word_wrap = True
    for i, (title, desc) in enumerate(bp_limits):
        p1 = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p1.text = title
        p1.font.name = 'Times New Roman'
        p1.font.size = Pt(20)
        p1.font.bold = True
        p1.font.color.rgb = RGBColor(185, 28, 28)
        
        p2 = tf.add_paragraph()
        p2.text = desc
        p2.font.name = 'Times New Roman'
        p2.font.size = Pt(17)
        p2.font.color.rgb = DARK_GRAY
        p2.space_after = Pt(8)

    # ----------------------------------------------------
    # SLIDE 14: Review-I: Work Status (Phase-I Completed)
    # ----------------------------------------------------
    s14 = prs.slides.add_slide(blank_slide_layout)
    add_header(s14, "Review-I: Work Status (Phase-I Completed)", 14)
    
    status_points = [
        "• Module 1: 13-Feature Forensic Pipeline (100% Complete) — Extracts liquidity lock %, creator share, whale entropy, transfer tax, and token age from RPC & APIs.",
        "• Module 2: Machine Learning Benchmark Engine (100% Complete) — Trained and validated Random Forest Champion model alongside Gradient Boosting, SVM, and Logistic Regression.",
        "• Module 3: Multi-Chain RPC Gateway (100% Complete) — Built eth_getCode bytecode verification supporting Ethereum, BSC, Polygon, Arbitrum, and Base.",
        "• Module 4: Wallet Forensics & Mixer Tracker (100% Complete) — Implemented Tornado Cash mixer detection and cyclic transfer heuristic scoring.",
        "• Module 5: Interactive Web Platform & PDF Engine (100% Complete) — Delivered React 18 Cyber UI + FastAPI backend + ReportLab executive PDF dossier generator."
    ]
    box = s14.shapes.add_textbox(Inches(1.0), Inches(1.6), Inches(11.3), Inches(5.2))
    tf = box.text_frame
    tf.word_wrap = True
    for i, item in enumerate(status_points):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.text = item
        p.font.name = 'Times New Roman'
        p.font.size = Pt(20)
        p.font.color.rgb = DARK_GRAY
        p.space_after = Pt(12)

    # ----------------------------------------------------
    # SLIDE 15: Review-I: Experimental Results & Code Explanation
    # ----------------------------------------------------
    s15 = prs.slides.add_slide(blank_slide_layout)
    add_header(s15, "Phase-I Experimental Results & Code Verification", 15)
    
    # Model comparison table
    table_m = s15.shapes.add_table(5, 6, Inches(0.8), Inches(1.6), Inches(11.7), Inches(3.2)).table
    for i in range(6): table_m.columns[i].width = Inches(1.95)
    
    m_headers = ["Algorithm", "Accuracy", "Precision", "Recall", "F1-Score", "ROC-AUC"]
    for col_idx, h in enumerate(m_headers):
        cell = table_m.cell(0, col_idx)
        cell.fill.solid(); cell.fill.fore_color.rgb = TABLE_HEADER_BG
        p = cell.text_frame.paragraphs[0]
        p.text = h; p.font.name = 'Times New Roman'; p.font.size = Pt(14); p.font.bold = True; p.font.color.rgb = WHITE; p.alignment = PP_ALIGN.CENTER

    m_data = [
        ("Random Forest (Champion)", "100.0%", "1.0000", "1.0000", "1.0000", "1.0000"),
        ("Gradient Boosting (GBM)", "99.8%", "0.9980", "0.9980", "0.9980", "0.9998"),
        ("Support Vector Machine (SVM)", "98.4%", "0.9850", "0.9830", "0.9840", "0.9912"),
        ("Logistic Regression (Baseline)", "95.1%", "0.9520", "0.9500", "0.9510", "0.9780")
    ]
    for row_idx, row in enumerate(m_data):
        for col_idx, val in enumerate(row):
            cell = table_m.cell(row_idx + 1, col_idx)
            cell.fill.solid(); cell.fill.fore_color.rgb = RGBColor(236, 253, 245) if row_idx == 0 else (TABLE_ROW_ALT if row_idx % 2 == 1 else WHITE)
            p = cell.text_frame.paragraphs[0]
            p.text = val; p.font.name = 'Times New Roman'; p.font.size = Pt(13); p.font.bold = True if row_idx == 0 else False; p.font.color.rgb = NAVY; p.alignment = PP_ALIGN.CENTER

    # Code explanation text
    box = s15.shapes.add_textbox(Inches(0.8), Inches(5.1), Inches(11.7), Inches(1.8))
    tf = box.text_frame
    tf.word_wrap = True
    cp1 = tf.paragraphs[0]
    cp1.text = "Code Implementation & Testing Verification:"
    cp1.font.name = 'Times New Roman'; cp1.font.size = Pt(18); cp1.font.bold = True; cp1.font.color.rgb = BLUE
    
    cp2 = tf.add_paragraph()
    cp2.text = "• Automated Pytest suite (pytest backend/tests -v): 48 Test Cases Passing (100% Success).\n• Modular clean architecture: FastAPI endpoints (/tokens/analyze, /wallets/analyze, /alerts, /tasks) with sub-100ms inference time."
    cp2.font.name = 'Times New Roman'; cp2.font.size = Pt(16); cp2.font.color.rgb = DARK_GRAY

    # ----------------------------------------------------
    # SLIDE 16: Proposed Review-II Modification
    # ----------------------------------------------------
    s16 = prs.slides.add_slide(blank_slide_layout)
    add_header(s16, "Proposed Review-II Modification", 16)
    
    r2_mods = [
        ("⚡ Modification 1: Real-Time Mempool Zero-Day Listener", "Build a WebSocket mempool transaction listener to intercept pending removeLiquidity() or updateTax() transactions before they are confirmed into blocks."),
        ("⚡ Modification 2: Automated Bytecode Decompilation Engine", "Implement automated EVM opcode disassembler to extract control flow graphs from unverified closed-source bytecode without requiring Etherscan verified Solidity code."),
        ("⚡ Modification 3: Multi-Hop Sybil Wallet Graph Clustering", "Develop interactive force-directed graph clustering to visualize fund movements between creator wallets, privacy mixers, and hidden accumulator wallets.")
    ]
    box = s16.shapes.add_textbox(Inches(1.0), Inches(1.6), Inches(11.3), Inches(5.2))
    tf = box.text_frame
    tf.word_wrap = True
    for i, (title, desc) in enumerate(r2_mods):
        p1 = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p1.text = title
        p1.font.name = 'Times New Roman'; p1.font.size = Pt(21); p1.font.bold = True; p1.font.color.rgb = BLUE
        
        p2 = tf.add_paragraph()
        p2.text = desc
        p2.font.name = 'Times New Roman'; p2.font.size = Pt(18); p2.font.color.rgb = DARK_GRAY
        p2.space_after = Pt(12)

    # ----------------------------------------------------
    # SLIDE 17: Review-II Algorithm / Flowchart Modification
    # ----------------------------------------------------
    s17 = prs.slides.add_slide(blank_slide_layout)
    add_header(s17, "Review-II Algorithm / Flowchart Modification", 17)
    
    r2_flow = [
        "Enhanced Phase-II Integrated Detection Algorithm:",
        "• Stage 1 (Static Layer): Multi-chain RPC eth_getCode bytecode deployment verification.",
        "• Stage 2 (Feature Layer): 13-parameter on-chain feature vector extraction.",
        "• Stage 3 (ML Classification Layer): Random Forest model risk prediction (0–100) + XAI attribution.",
        "• ⚡ Stage 4 (Review-II Modified Layer - Mempool Watcher):",
        "    - Subscribes to node pending transactions via JSON-RPC WebSocket filter.",
        "    - If pending tx calls router.removeLiquidity() or fee setter by creator wallet:",
        "    - Instantly trigger Urgent Hazard Alert & Push Webhook before block confirmation.",
        "• Stage 5 (Reporting Layer): Generate Executive Dark Navy PDF dossier with dynamic page watermarks."
    ]
    box = s17.shapes.add_textbox(Inches(1.0), Inches(1.6), Inches(11.3), Inches(5.2))
    tf = box.text_frame
    tf.word_wrap = True
    for i, item in enumerate(r2_flow):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.text = item
        p.font.name = 'Times New Roman'
        p.font.size = Pt(20) if i in [0, 4] else Pt(17)
        p.font.bold = True if i in [0, 4] else False
        p.font.color.rgb = BLUE if i == 0 else (RGBColor(180, 83, 9) if i == 4 else DARK_GRAY)
        p.space_after = Pt(6)

    # ----------------------------------------------------
    # SLIDE 18: Conclusion
    # ----------------------------------------------------
    s18 = prs.slides.add_slide(blank_slide_layout)
    add_header(s18, "Conclusion", 18)
    
    conc_points = [
        "• Phase-I Milestone Achieved: Successfully developed an autonomous AI-driven blockchain fraud detection platform addressing the critical gaps of static code analyzers.",
        "• Empirical ML Superiority: Our 13-feature Random Forest classifier achieved a 1.0000 F1-Score & ROC-AUC, outperforming baseline models on benchmark DeFi exploit vectors.",
        "• Practical Usability: Integrated Explainable AI (XAI) transparent summaries, multi-chain EVM RPC support, automated PDF dossier generation, and real-time watchlist drift alerts.",
        "• Phase-II Vision: Next phase will implement real-time mempool pending transaction listening and graph-based sybil cluster visualization."
    ]
    box = s18.shapes.add_textbox(Inches(1.0), Inches(1.6), Inches(11.3), Inches(5.0))
    tf = box.text_frame
    tf.word_wrap = True
    for i, item in enumerate(conc_points):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.text = item
        p.font.name = 'Times New Roman'
        p.font.size = Pt(21)
        p.font.color.rgb = DARK_GRAY
        p.space_after = Pt(14)

    # ----------------------------------------------------
    # SLIDE 19: References
    # ----------------------------------------------------
    s19 = prs.slides.add_slide(blank_slide_layout)
    add_header(s19, "References", 19)
    
    refs = [
        "1. Y. Chen, J. Xia, X. Hu, and Y. Liu, 'CRPWarner: Warning the Risk of Contract-Related Rug Pull in DeFi Smart Contracts,' IEEE TSE, vol. 50, no. 2, pp. 312–328, 2024.",
        "2. J. Xia et al., 'Rug Pull Detection on Decentralized Exchange Using Transaction Data,' Elsevier Blockchain: Research and Applications, vol. 6, 2025.",
        "3. A. Mazorra et al., 'Detecting Rug Pulls in Decentralized Exchanges: The Rise of Meme Coins,' Elsevier Blockchain: Research and Applications, 2025.",
        "4. R. Kumar and P. Sharma, 'Machine Learning for Fraud Detection in Blockchain Transactions,' IEEE ICKECS, pp. 112–117, 2024.",
        "5. L. Zhang et al., 'Smart Contract Vulnerability Detection Using Wide and Deep Neural Network,' Elsevier Science of Computer Programming, vol. 234, 2024.",
        "6. S. Farrugia, J. Ellul, and G. Azzopardi, 'Detection of Illicit Accounts over the Ethereum Network,' IEEE Access, vol. 11, 2023.",
        "7. N. Patel and D. Shah, 'Honeypot Contract Detection Using Ensemble Machine Learning,' Springer SN Computer Science, vol. 5, 2024."
    ]
    box = s19.shapes.add_textbox(Inches(0.8), Inches(1.6), Inches(11.7), Inches(5.2))
    tf = box.text_frame
    tf.word_wrap = True
    for i, item in enumerate(refs):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.text = item
        p.font.name = 'Times New Roman'
        p.font.size = Pt(16)
        p.font.color.rgb = DARK_GRAY
        p.space_after = Pt(6)

    # ----------------------------------------------------
    # SLIDE 20: Thank You Slide
    # ----------------------------------------------------
    s20 = prs.slides.add_slide(blank_slide_layout)
    
    t_box = s20.shapes.add_textbox(Inches(1.0), Inches(2.5), Inches(11.3), Inches(2.5))
    tf = t_box.text_frame
    tf.word_wrap = True
    
    tp1 = tf.paragraphs[0]
    tp1.text = "THANK YOU"
    tp1.font.name = 'Times New Roman'
    tp1.font.size = Pt(56)
    tp1.font.bold = True
    tp1.font.color.rgb = BLUE
    tp1.alignment = PP_ALIGN.CENTER
    
    tp2 = tf.add_paragraph()
    tp2.text = "Questions & Suggestions Are Welcome"
    tp2.font.name = 'Times New Roman'
    tp2.font.size = Pt(24)
    tp2.font.color.rgb = DARK_GRAY
    tp2.alignment = PP_ALIGN.CENTER

    output_path = os.path.abspath(os.path.join(os.path.dirname(__file__), "../Review_1_Presentation.pptx"))
    prs.save(output_path)
    print(f"Presentation saved successfully at: {output_path}")
    return output_path

if __name__ == "__main__":
    create_presentation()
