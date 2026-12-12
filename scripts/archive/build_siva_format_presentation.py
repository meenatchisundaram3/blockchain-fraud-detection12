import os
import shutil
import copy
import pptx
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.enum.shapes import MSO_SHAPE_TYPE

COLOR_PRIMARY = RGBColor(0x10, 0x28, 0x41)   # Dark navy
COLOR_BODY = RGBColor(0x1F, 0x2A, 0x33)      # Charcoal
COLOR_BLUE = RGBColor(0x00, 0x70, 0xC0)      # Header accent blue
COLOR_GREEN = RGBColor(0x0E, 0x7C, 0x7B)     # Completed teal/green
COLOR_RED = RGBColor(0xC0, 0x20, 0x2D)       # Highlight red
COLOR_RED_DARK = RGBColor(0xC0, 0x00, 0x00)  # Dark red
COLOR_PAGE_NUM = RGBColor(0x5A, 0x65, 0x70)  # Subdued gray

def set_run_font(run, font_name="Times New Roman", size_pt=20.0, bold=False, color=None):
    run.font.name = font_name
    if size_pt:
        run.font.size = Pt(size_pt)
    run.font.bold = bold
    if color:
        run.font.color.rgb = color

def clear_paragraphs(tf):
    p0 = tf.paragraphs[0]
    p0.text = ""
    for r in list(p0.runs):
        r._r.getparent().remove(r._r)
    for p in tf.paragraphs[1:]:
        p_elem = p._p
        p_elem.getparent().remove(p_elem)
    return tf.paragraphs[0]

def add_bullet_item(tf, prefix, body, font_name="Times New Roman", size_pt=20.0, prefix_bold=True, prefix_color=None, body_color=None):
    if len(tf.paragraphs) == 1 and tf.paragraphs[0].text == "":
        p = tf.paragraphs[0]
    else:
        p = tf.add_paragraph()
    
    if prefix:
        r1 = p.add_run()
        r1.text = prefix
        set_run_font(r1, font_name, size_pt, prefix_bold, prefix_color)
    
    if body:
        r2 = p.add_run()
        r2.text = body
        set_run_font(r2, font_name, size_pt, False, body_color)
    return p

def set_slide_header_and_page(slide, title_text, page_str=None):
    for shape in slide.shapes:
        if shape.has_text_frame:
            txt = shape.text_frame.text.strip()
            # If shape is a title placeholder or title textbox
            if shape.name.startswith("Title") or "Instruction" in txt or "Outline" in txt or "Introduction" in txt or "Problem" in txt or "Survey" in txt or "Summary" in txt or "Gap" in txt or "Overview" in txt or "Methodology" in txt or "Algorithm" in txt or "Results" in txt or "Status" in txt or "Modification" in txt or "Conclusion" in txt or "References" in txt:
                p = clear_paragraphs(shape.text_frame)
                r = p.add_run()
                r.text = title_text
                set_run_font(r, "Times New Roman", 36.0, True, COLOR_PRIMARY)
            elif "/ 20" in txt or txt in ["2", "3", "4", "5", "6", "7", "8", "9", "10", "11", "12", "13", "14", "15", "16", "17", "18", "19", "20"]:
                if page_str:
                    p = clear_paragraphs(shape.text_frame)
                    r = p.add_run()
                    r.text = page_str
                    set_run_font(r, "Times New Roman", 20.0, False, COLOR_PAGE_NUM)

def clone_slide(prs, source_slide):
    new_slide = prs.slides.add_slide(source_slide.slide_layout)
    for shape in source_slide.shapes:
        new_el = copy.deepcopy(shape.element)
        new_slide.shapes._spTree.append(new_el)
    return new_slide

def build_siva_format_presentation():
    base_ppt_path = "hari.pptx"
    prs = pptx.Presentation(base_ppt_path)
    print(f"Loaded {base_ppt_path} with {len(prs.slides)} slides.")

    # We need exactly 20 slides matching siva_review_1.pdf:
    # 1. Title
    # 2. Presentation Outline
    # 3. Introduction
    # 4. Problem Statement & Objectives
    # 5. System Flow Diagram (User POV Architecture)
    # 6. Literature Survey (1 of 2)
    # 7. Literature Survey (2 of 2)
    # 8. Literature Summary
    # 9. Research Gap Identified
    # 10. Base Paper Overview
    # 11. Base Paper Methodology
    # 12. Base Paper Algorithm/Flow chart
    # 13. Base Paper Results
    # 14. Base Paper Results (Key Limitations)
    # 15. Review-I: Work Status
    # 16. Proposed Review-II Modification
    # 17. Review-II Algorithm / Flow chart Modification
    # 18. Conclusion
    # 19. References
    # 20. Thank you

    # In hari.pptx:
    # Slide 0: Title
    # Slide 1: Instruction to students (We will convert this to Slide 2: Presentation Outline!)
    # Slide 2: Presentation Outline in hari (We will convert this to Slide 5: System Flow Diagram!)
    # Slide 3: Introduction
    # Slide 4: Problem Statement & Objectives
    # Slide 5: Literature Survey (1 of 2)
    # Slide 6: Literature Survey (2 of 2)
    # Slide 7: Literature Summary
    # Slide 8: Research Gap Identified
    # Slide 9: Base Paper Overview
    # Slide 10: Base Paper Methodology
    # Slide 11: Base Paper Algorithm/Flow chart
    # Slide 12: Base Paper Results
    # Slide 13: Review-I: Work Status
    # Slide 14: Proposed Review-II Modification
    # Slide 15: Review-II Algorithm / Flow chart Modification
    # Slide 16: Conclusion
    # Slide 17: References
    # Slide 18: Thank you
    # That is 19 slides. We need 1 more slide for Slide 14 (Base Paper Limitations)!
    # Let's clone Slide 16 (Conclusion / simple bullet layout) to insert Base Paper Limitations.

    # Let's first clone a slide to get to 20 slides total
    clone_slide(prs, prs.slides[16]) # Duplicate Conclusion layout
    print("Now presentation has", len(prs.slides), "slides.")

    # =========================================================================
    # SLIDE 1: Title Slide
    # =========================================================================
    s1 = prs.slides[0]
    for shape in s1.shapes:
        if shape.has_text_frame:
            txt = shape.text_frame.text
            if "PROJECT TITLE" in txt:
                p = clear_paragraphs(shape.text_frame)
                p.alignment = PP_ALIGN.CENTER
                r = p.add_run()
                r.text = "PROJECT TITLE : AEGIS AI: AI-BASED BLOCKCHAIN FRAUD AND RUG PULL DETECTION PLATFORM"
                set_run_font(r, "Times New Roman", 24.0, True, None)
            elif "Krishnahari" in txt or "Reg.No" in txt or "Name" in txt:
                p0 = clear_paragraphs(shape.text_frame)
                r0 = p0.add_run()
                r0.text = "Name : S. Meenatchi Sundaram"
                set_run_font(r0, "Times New Roman", 24.0, True, None)
                p1 = shape.text_frame.add_paragraph()
                r1 = p1.add_run()
                r1.text = "Reg.No (421123106029)"
                set_run_font(r1, "Times New Roman", 24.0, True, None)
            elif "SUPERVISOR" in txt:
                p0 = clear_paragraphs(shape.text_frame)
                p0.alignment = PP_ALIGN.CENTER
                r0 = p0.add_run()
                r0.text = "SUPERVISOR : "
                set_run_font(r0, "Times", 20.0, True, COLOR_BLUE)
                p1 = shape.text_frame.add_paragraph()
                p1.alignment = PP_ALIGN.CENTER
                r1 = p1.add_run()
                r1.text = "Mrs. R. Shalini, (AP / AI&DS)"
                set_run_font(r1, "Times New Roman", 24.0, True, None)

    # =========================================================================
    # SLIDE 2: Presentation Outline (Converted from Slide 1 Instruction)
    # =========================================================================
    s2 = prs.slides[1]
    # Set Title
    for shape in s2.shapes:
        if shape.name.startswith("Title") or "Instruction" in shape.text_frame.text:
            p = clear_paragraphs(shape.text_frame)
            r = p.add_run()
            r.text = "Presentation Outline"
            set_run_font(r, "Times New Roman", 36.0, True, COLOR_PRIMARY)
        elif shape.has_text_frame:
            # Body textbox
            clear_paragraphs(shape.text_frame)
            outline_items = [
                "• Introduction",
                "• Literature Survey (10 papers)",
                "• Research Gap",
                "• Objectives",
                "• System Flow Diagram (User Point of View Architecture)",
                "• Base Paper Study — overview, methodology block diagram, algorithm, results & limitations (keep as published)",
                "• Phase I — Base paper outcome",
                "• Phase II — Modified work",
                "• Conclusion",
                "• References"
            ]
            for item in outline_items:
                p = shape.text_frame.add_paragraph() if shape.text_frame.paragraphs[0].text != "" else shape.text_frame.paragraphs[0]
                r = p.add_run()
                r.text = item
                set_run_font(r, "Times New Roman", 21.0, False, COLOR_BODY)
                # Small spacing
                p_sp = shape.text_frame.add_paragraph()
                p_sp.text = ""

    # Add page number to Slide 2
    tb_page = s2.shapes.add_textbox(Inches(11.0), Inches(0.4), Inches(2.0), Inches(0.5))
    p_num = tb_page.text_frame.paragraphs[0]
    r_num = p_num.add_run()
    r_num.text = "2 / 20"
    set_run_font(r_num, "Times New Roman", 20.0, False, COLOR_PAGE_NUM)

    # =========================================================================
    # SLIDE 3: Introduction (s3 = prs.slides[3] in original hari, but let's re-order properly)
    # Wait, in hari:
    # slide[2] was Presentation Outline in hari.
    # Let's convert slide[2] into SLIDE 5: System Flow Diagram!
    # And slide[3] is Introduction -> becomes SLIDE 3!
    # =========================================================================

    # SLIDE 3: Introduction (hari slide index 3)
    s3 = prs.slides[3]
    for shape in s3.shapes:
        if shape.has_text_frame:
            txt = shape.text_frame.text.strip()
            if "/ 20" in txt or txt in ["3", "4"]:
                p = clear_paragraphs(shape.text_frame)
                r = p.add_run()
                r.text = "3 / 20"
                set_run_font(r, "Times New Roman", 20.0, False, COLOR_PAGE_NUM)
            elif shape.name == "TextBox 1" or len(txt) > 30:
                clear_paragraphs(shape.text_frame)
                intro_points = [
                    ("Broad Field : ", "Artificial Intelligence and Blockchain Security (FinTech) — applying AI to detect financial fraud in decentralized networks.\n"),
                    ("Sub-domain : ", "Smart Contract Vulnerability and Fraud Detection — automated inspection of contract bytecode, token liquidity, and transactions.\n"),
                    ("Problem Area : ", "Over $2.8B is stolen annually in crypto rug pulls. Scammers launch malicious tokens with hidden traps (99% sell tax or liquidity theft) that drain investor funds.\n"),
                    ("Project Focus : ", "AEGIS AI unifies multi-chain RPC telemetry, 13 automated risk features, Random Forest classification, and Explainable AI (XAI) to inspect tokens in sub-150 milliseconds.\n"),
                    ("Objective : ", "To develop an easy-to-use, real-time fraud defense platform that provides a 0–100 trust score, plain-English explanations, and pre-block trade alerts before money is lost.")
                ]
                for prefix, body in intro_points:
                    add_bullet_item(shape.text_frame, prefix, body, "Times New Roman", 20.0, True, COLOR_PRIMARY, COLOR_BODY)
                    p_sp = shape.text_frame.add_paragraph()
                    p_sp.text = ""

    # =========================================================================
    # SLIDE 4: Problem Statement & Objectives (hari slide index 4)
    # =========================================================================
    s4 = prs.slides[4]
    for shape in s4.shapes:
        if "Rectangle" in shape.name and shape.has_text_frame:
            clear_paragraphs(shape.text_frame)
            p = shape.text_frame.paragraphs[0]
            r1 = p.add_run()
            r1.text = "Problem Statement:\n"
            set_run_font(r1, "Times New Roman", 22.0, True, COLOR_PRIMARY)
            r2 = p.add_run()
            r2.text = "Decentralized Finance (DeFi) allows anyone to create tokens without identity verification. Fraudsters exploit this to create hidden backdoors, extreme taxes (up to 99%), and sudden liquidity draining traps (rug pulls). Existing security tools only analyze static code after attacks happen, leaving everyday investors without real-time protection or clear explanations."
            set_run_font(r2, "Times New Roman", 20.0, False, COLOR_BODY)
        elif shape.name == "Text 5" and shape.has_text_frame:
            clear_paragraphs(shape.text_frame)
            p0 = shape.text_frame.paragraphs[0]
            r0 = p0.add_run()
            r0.text = "Objective :\n"
            set_run_font(r0, "Times New Roman", 22.0, True, COLOR_PRIMARY)

            objectives = [
                "• To automate smart contract bytecode and liquidity retrieval across 5 EVM networks using RPC nodes.",
                "• To extract 13 key risk features covering liquidity lock %, creator wallet share, and buy/sell tax traps.",
                "• To classify smart contracts as Safe, Suspicious, or Malicious using a trained Random Forest classifier.",
                "• To provide transparent, plain-English risk explanations using Explainable AI (XAI).",
                "• To deliver an interactive user dashboard with instant pre-trade verdicts and downloadable PDF audit reports.",
                "• To intercept pending scam transactions in real time using a WebSocket mempool listener before confirmation."
            ]
            for obj in objectives:
                p = shape.text_frame.add_paragraph()
                r = p.add_run()
                r.text = obj
                set_run_font(r, "Times New Roman", 19.0, False, COLOR_BODY)
        elif shape.has_text_frame and ("/ 20" in shape.text_frame.text or shape.text_frame.text.strip() == "4"):
            p = clear_paragraphs(shape.text_frame)
            r = p.add_run()
            r.text = "4 / 20"
            set_run_font(r, "Times New Roman", 20.0, False, COLOR_PAGE_NUM)

    # =========================================================================
    # SLIDE 5: System Flow Diagram (Converted from hari slide index 2)
    # =========================================================================
    s5 = prs.slides[2]
    # Remove existing shapes and add title + picture
    for shape in list(s5.shapes):
        sp = shape._element
        sp.getparent().remove(sp)
    
    # Add Title
    tb_title = s5.shapes.add_textbox(Inches(0.8), Inches(0.4), Inches(10.0), Inches(0.8))
    p = tb_title.text_frame.paragraphs[0]
    r = p.add_run()
    r.text = "System Flow Diagram :"
    set_run_font(r, "Times New Roman", 36.0, True, COLOR_PRIMARY)

    # Add page number
    tb_page = s5.shapes.add_textbox(Inches(11.0), Inches(0.4), Inches(2.0), Inches(0.5))
    p_num = tb_page.text_frame.paragraphs[0]
    r_num = p_num.add_run()
    r_num.text = "5 / 20"
    set_run_font(r_num, "Times New Roman", 20.0, False, COLOR_PAGE_NUM)

    # Add System Architecture Image
    sys_img = "User_Point_of_View_Architecture.png"
    if os.path.exists(sys_img):
        s5.shapes.add_picture(sys_img, Inches(0.8), Inches(1.3), Inches(11.7), Inches(5.8))

    # =========================================================================
    # SLIDE 6: Literature Survey (1 of 2) (hari slide index 5)
    # =========================================================================
    s6 = prs.slides[5]
    for shape in s6.shapes:
        if shape.has_table:
            table = shape.table
            papers_part1 = [
                ("Chen et al. (2024)", "CRPWarner: Warning Risk of Contract-Related Rug Pulls", "Static Bytecode Analysis + CFG Traversal", "91.80% precision on exploit patterns", "No live liquidity tracking or wallet monitoring"),
                ("Xia et al. (2025)", "Rug Pull Detection on DEX Using Transaction Data", "Time-window feature extraction + RF", "Detects rug pulls within first 24 hours", "Uniswap V3 specific; ignores contract code"),
                ("Mazorra et al. (2025)", "Detecting Rug Pulls in DEXs: The Rise of Meme Coins", "Checksum fingerprinting + Gradient Boost", ">98% detection on meme coin scams", "Easily evaded if scammer alters code slightly"),
                ("Kumar & Sharma (2024)", "ML for Fraud Detection in Blockchain Transactions", "Random Forest / SVM / Isolation Forest", "98.20% accuracy on transaction anomalies", "Generic transaction fraud; not DeFi specific"),
                ("Zhang et al. (2024)", "Smart Contract Vulnerability Using Wide & Deep NN", "Wide & Deep Neural Network on Opcodes", "Outperforms static vulnerability tools", "Targets reentrancy, misses liquidity exit scams"),
            ]
            for row_idx, paper in enumerate(papers_part1, start=1):
                for col_idx, text in enumerate(paper):
                    cell = table.cell(row_idx, col_idx)
                    p = clear_paragraphs(cell.text_frame)
                    r = p.add_run()
                    r.text = text
                    font_size = 14.0 if col_idx == 1 else 17.0
                    set_run_font(r, "Times New Roman", font_size, False, None)
        elif shape.has_text_frame and ("/ 20" in shape.text_frame.text or shape.text_frame.text.strip() == "5"):
            p = clear_paragraphs(shape.text_frame)
            r = p.add_run()
            r.text = "6 / 20"
            set_run_font(r, "Times New Roman", 20.0, False, COLOR_PAGE_NUM)

    # =========================================================================
    # SLIDE 7: Literature Survey (2 of 2) (hari slide index 6)
    # =========================================================================
    s7 = prs.slides[6]
    for shape in s7.shapes:
        if shape.has_table:
            table = shape.table
            papers_part2 = [
                ("Farrugia et al. (2023)", "Detection of Illicit Accounts on Ethereum", "XGBoost on EOA transaction histories", "High detection on illicit wallets", "Misses newly created factory scam contracts"),
                ("Torres et al. (2021)", "ConFuzzius: Hybrid Fuzzer for Smart Contracts", "Evolutionary Fuzzing + Taint Analysis", "High coverage of critical Solidity bugs", "Very high latency (several minutes per contract)"),
                ("Permenev et al. (2020)", "VerX: Safety Verification of Smart Contracts", "Automated Temporal Logic Prover", "Proves functional invariants mathematically", "Requires manual formal contract specifications"),
                ("Feist et al. (2019)", "Slither: A Static Analysis Framework", "Static Intermediate Representation SSA", "Fast AST linting across Solidity files", "High false positive rate; no ML scoring"),
                ("Gudgeon et al. (2020)", "SoK: Decentralized Finance (DeFi) Attacks", "Comprehensive Taxonomy of DeFi Exploits", "Systematized flash loans and oracle bugs", "Descriptive survey; no detection implementation"),
            ]
            for row_idx, paper in enumerate(papers_part2, start=1):
                for col_idx, text in enumerate(paper):
                    cell = table.cell(row_idx, col_idx)
                    p = clear_paragraphs(cell.text_frame)
                    r = p.add_run()
                    r.text = text
                    font_size = 14.0 if col_idx == 1 else 17.0
                    set_run_font(r, "Times New Roman", font_size, False, None)
        elif shape.has_text_frame and ("/ 20" in shape.text_frame.text or shape.text_frame.text.strip() == "6"):
            p = clear_paragraphs(shape.text_frame)
            r = p.add_run()
            r.text = "7 / 20"
            set_run_font(r, "Times New Roman", 20.0, False, COLOR_PAGE_NUM)

    # =========================================================================
    # SLIDE 8: Literature Summary (hari slide index 7)
    # =========================================================================
    s8 = prs.slides[7]
    for shape in s8.shapes:
        if shape.name == "TextBox 1" and shape.has_text_frame:
            clear_paragraphs(shape.text_frame)
            sum_points = [
                "=> Reported accuracies across reviewed papers range from ~85% to ~98.2% (with F1-scores up to 96.45%), using static CFG analysis, fuzzing, AST linting, and machine learning models.",
                "=> High-performing static tools (e.g., Slither, CRPWarner) inspect bytecode logic but operate in COMPLETE ISOLATION from real-time DEX liquidity pool reserves and token holder balances.",
                "=> Machine learning models on transaction data achieve high anomaly detection accuracy, but produce BLACK-BOX probability scores without Explainable AI (XAI) feature attribution.",
                "=> Existing solutions are SINGLE-CHAIN ISOLATED (mostly Ethereum mainnet), leaving fast-growing Layer-2 blockchains (BSC, Polygon, Arbitrum, Base) unprotected.",
                "=> Very few studies combine (a) multi-chain RPC bytecode checks, (b) 13-feature liquidity/tax extraction, (c) Random Forest scoring, (d) transparent Explainable AI, and (e) live mempool transaction interception — the exact unified space targeted by AEGIS AI."
            ]
            for pt in sum_points:
                p = shape.text_frame.add_paragraph() if shape.text_frame.paragraphs[0].text != "" else shape.text_frame.paragraphs[0]
                r = p.add_run()
                r.text = pt
                set_run_font(r, "Times New Roman", 20.0, False, COLOR_BODY)
                p_sp = shape.text_frame.add_paragraph()
                p_sp.text = ""
        elif shape.has_text_frame and ("/ 20" in shape.text_frame.text or shape.text_frame.text.strip() == "7"):
            p = clear_paragraphs(shape.text_frame)
            r = p.add_run()
            r.text = "8 / 20"
            set_run_font(r, "Times New Roman", 20.0, False, COLOR_PAGE_NUM)

    # =========================================================================
    # SLIDE 9: Research Gap Identified (hari slide index 8)
    # =========================================================================
    s9 = prs.slides[8]
    gap_texts = [
        "1. Blind to Real-Time DEX Liquidity : Static analyzers only inspect code; they cannot track whether liquidity is locked or being drained on Uniswap/PancakeSwap.",
        "2. Black-Box Decision Confusion : Existing models show a single probability without explaining what features (e.g., 99% sell fee, hidden mint) caused the risk.",
        "3. Single-Chain Ethereum Isolation : Most tools only scan Ethereum, leaving users unprotected on fast, low-cost networks like BNB Chain, Polygon, Arbitrum, and Base.",
        "4. Post-Exploit Detection Latency : Current tools flag scams only after blocks finalize and investor capital is already stolen.",
        "5. Complex Developer Interfaces : Tools require command-line expertise, lacking an intuitive dashboard and downloadable PDF audit reports for everyday users."
    ]
    gap_targets = ["Text 5", "Text 8", "Text 11", "Text 14"]
    gap_descriptions = [
        "Limited liquidity pool tracking across decentralized exchanges, leaving analyzers blind to sudden liquidity removals and timelock evasions.",
        "Black-box scoring outputs scalar probabilities without Explainable AI (SHAP / waterfall attribution) to justify why a token was flagged.",
        "Single-chain isolation restricts existing tools to Ethereum mainnet, leaving booming Layer-2 networks (BSC, Polygon, Arbitrum, Base) unprotected.",
        "Post-exploit detection latency flags attacks only after blocks finalize, missing real-time mempool pending transaction interception."
    ]
    for s_name, g_txt in zip(gap_targets, gap_descriptions):
        for shape in s9.shapes:
            if shape.name == s_name and shape.has_text_frame:
                clear_paragraphs(shape.text_frame)
                p = shape.text_frame.paragraphs[0]
                r = p.add_run()
                r.text = g_txt
                set_run_font(r, "Times New Roman", 20.0, False, COLOR_BODY)

    for shape in s9.shapes:
        if shape.name == "Text 1" and shape.has_text_frame:
            clear_paragraphs(shape.text_frame)
            p = shape.text_frame.paragraphs[0]
            r = p.add_run()
            r.text = "Research Gap Identified"
            set_run_font(r, "Times New Roman", 36.0, True, COLOR_PRIMARY)
        elif shape.has_text_frame and ("/ 20" in shape.text_frame.text or shape.text_frame.text.strip() in ["8", "9"]):
            p = clear_paragraphs(shape.text_frame)
            r = p.add_run()
            r.text = "9 / 20"
            set_run_font(r, "Times New Roman", 20.0, False, COLOR_PAGE_NUM)
            set_run_font(r, "Times New Roman", 20.0, False, COLOR_PAGE_NUM)

    # =========================================================================
    # SLIDE 10: Base Paper Overview (hari slide index 9)
    # =========================================================================
    s10 = prs.slides[9]
    for shape in s10.shapes:
        if shape.has_table:
            table = shape.table
            base_overview = [
                ("Authors /Journal /Year", "Y. Chen, J. Xia, X. Hu, & Y. Liu / IEEE Transactions on Software Engineering (IEEE TSE) / Year: 2024."),
                ("Title of the paper ", "CRPWarner: Warning the Risk of Contract-Related Rug Pull in DeFi Smart Contracts."),
                ("Objectives ", "i) Automatically detect contract-related rug pulls from EVM bytecode without source code.\nii) Identify 3 critical exploit patterns: Fee modification traps, owner-only withdrawals, and fake burns.\niii) Construct Control Flow Graphs (CFGs) to inspect write permissions and privileged modifiers."),
                ("Methodology  ", "Bytecode Disassembly: Converts raw hex bytecode into operational opcodes (PUSH, JUMP, SLOAD, SSTORE).\nCFG Construction: Partitions opcodes into basic blocks demarcated by jump targets.\nPath Traversal: Analyzes execution branches to check owner privilege modifiers (onlyOwner).\nPattern Matching: Flags bytecode matching malicious exploit templates and outputs hazard labels.")
            ]
            for row_idx, (k, v) in enumerate(base_overview):
                cell_k = table.cell(row_idx, 0)
                p_k = clear_paragraphs(cell_k.text_frame)
                r_k = p_k.add_run()
                r_k.text = k
                set_run_font(r_k, "Times New Roman", 18.0, True, COLOR_PRIMARY)
                
                cell_v = table.cell(row_idx, 1)
                p_v = clear_paragraphs(cell_v.text_frame)
                r_v = p_v.add_run()
                r_v.text = v
                set_run_font(r_v, "Times New Roman", 18.0, False, COLOR_BODY)
        elif shape.has_text_frame and ("/ 20" in shape.text_frame.text or shape.text_frame.text.strip() == "9"):
            p = clear_paragraphs(shape.text_frame)
            r = p.add_run()
            r.text = "10 / 20"
            set_run_font(r, "Times New Roman", 20.0, False, COLOR_PAGE_NUM)

    # =========================================================================
    # SLIDE 11: Base Paper Methodology (hari slide index 10)
    # =========================================================================
    s11 = prs.slides[10]
    for shape in list(s11.shapes):
        if shape.shape_type == MSO_SHAPE_TYPE.PICTURE:
            left, top, width, height = shape.left, shape.top, shape.width, shape.height
            sp = shape._element
            sp.getparent().remove(sp)
            s11.shapes.add_picture("Base_Paper_Methodology.png", left, top, width, height)
            break
    for shape in s11.shapes:
        if shape.name == "Shape 20" and shape.has_text_frame:
            clear_paragraphs(shape.text_frame)
            p = shape.text_frame.paragraphs[0]
            r = p.add_run()
            r.text = "Static Bytecode & Control Flow Graph (CFG) Analysis"
            set_run_font(r, "Times New Roman", 26.0, True, COLOR_PRIMARY)
        elif shape.name == "Text 22" and shape.has_text_frame:
            clear_paragraphs(shape.text_frame)
            p = shape.text_frame.paragraphs[0]
            r = p.add_run()
            r.text = "Smart Contract Bytecode → Opcode Disassembly → Basic Block Construction → Control Flow Graph (CFG) Traversal → Malicious Pattern Matching → Rug Pull Risk Classification"
            set_run_font(r, "Times New Roman", 20.0, False, COLOR_BODY)
        elif shape.has_text_frame and ("/ 20" in shape.text_frame.text or shape.text_frame.text.strip() == "10"):
            p = clear_paragraphs(shape.text_frame)
            r = p.add_run()
            r.text = "11 / 20"
            set_run_font(r, "Times New Roman", 20.0, False, COLOR_PAGE_NUM)

    # =========================================================================
    # SLIDE 12: Base Paper Algorithm / Flow chart (hari slide index 11)
    # =========================================================================
    s12 = prs.slides[11]
    for shape in s12.shapes:
        if shape.name == "TextBox 1" and shape.has_text_frame:
            clear_paragraphs(shape.text_frame)
            algo_steps = [
                ("Step 1: ", "Acquire verified smart contract EVM bytecode and Solidity source from Etherscan API.\n"),
                ("Step 2: ", "Parse raw binary bytecode into sequential opcodes (PUSH, JUMP, SLOAD, SSTORE) and isolate runtime code.\n"),
                ("Step 3: ", "Partition opcode sequence into basic code blocks demarcated by JUMP and JUMPI jump targets.\n"),
                ("Step 4: ", "Construct directed Control Flow Graph (CFG) representing inter-block execution branching.\n"),
                ("Step 5: ", "Traverse CFG paths to inspect state-variable write permissions (SSTORE) and caller privilege checks.\n"),
                ("Step 6: ", "Match graph against 3 exploit patterns: Fee modification traps, unconstrained owner withdrawals, and fake burns.\n"),
                ("Step 7: ", "Flag contracts violating security invariants as Malicious and generate static diagnostic report.")
            ]
            for step_prefix, step_body in algo_steps:
                add_bullet_item(shape.text_frame, step_prefix, step_body, "Times New Roman", 19.0, True, COLOR_PRIMARY, COLOR_BODY)
                p_sp = shape.text_frame.add_paragraph()
                p_sp.text = ""
        elif shape.has_text_frame and ("/ 20" in shape.text_frame.text or shape.text_frame.text.strip() == "11"):
            p = clear_paragraphs(shape.text_frame)
            r = p.add_run()
            r.text = "12 / 20"
            set_run_font(r, "Times New Roman", 20.0, False, COLOR_PAGE_NUM)

    # =========================================================================
    # SLIDE 13: Base Paper Results (hari slide index 12)
    # =========================================================================
    s13 = prs.slides[12]
    for shape in s13.shapes:
        if shape.has_table:
            table = shape.table
            base_results = [
                ("Evaluated Model / Metric", "Experimental Result (Chen et al., 2024)"),
                ("Etherscan Evaluated Contracts", "12,480 Smart Contracts"),
                ("Malicious Exploits Identified", "1,324 Rug Pull Contracts"),
                ("Model Precision", "91.80%"),
                ("Model Recall", "89.40%"),
                ("Model F1-Score", "90.60%"),
                ("Average Scan Latency", "4.2 seconds per contract")
            ]
            base_results = base_results[:len(table.rows)]
            for row_idx, (m, r_val) in enumerate(base_results):
                cell_m = table.cell(row_idx, 0)
                p_m = clear_paragraphs(cell_m.text_frame)
                r_m = p_m.add_run()
                r_m.text = m
                set_run_font(r_m, "Times New Roman", 20.0, row_idx == 0, COLOR_PRIMARY if row_idx == 0 else COLOR_BODY)
                
                cell_r = table.cell(row_idx, 1)
                p_r = clear_paragraphs(cell_r.text_frame)
                r_r = p_r.add_run()
                r_r.text = r_val
                set_run_font(r_r, "Times New Roman", 20.0, row_idx == 0, COLOR_PRIMARY if row_idx == 0 else COLOR_BODY)
        elif shape.has_text_frame and ("/ 20" in shape.text_frame.text or shape.text_frame.text.strip() == "12"):
            p = clear_paragraphs(shape.text_frame)
            r = p.add_run()
            r.text = "13 / 20"
            set_run_font(r, "Times New Roman", 20.0, False, COLOR_PAGE_NUM)

    # =========================================================================
    # SLIDE 14: Base Paper Results (Key Limitations) (Newly Cloned Slide!)
    # =========================================================================
    s14 = prs.slides[19] # The cloned slide at the end
    # Clear shapes and rebuild as Base Paper Limitations
    for shape in list(s14.shapes):
        sp = shape._element
        sp.getparent().remove(sp)

    # Title
    tb_t14 = s14.shapes.add_textbox(Inches(0.8), Inches(0.4), Inches(10.0), Inches(0.8))
    p14 = tb_t14.text_frame.paragraphs[0]
    r14 = p14.add_run()
    r14.text = "Base Paper Results : Key Limitations"
    set_run_font(r14, "Times New Roman", 36.0, True, COLOR_PRIMARY)

    # Page Num
    tb_p14 = s14.shapes.add_textbox(Inches(11.0), Inches(0.4), Inches(2.0), Inches(0.5))
    p_num14 = tb_p14.text_frame.paragraphs[0]
    r_num14 = p_num14.add_run()
    r_num14.text = "14 / 20"
    set_run_font(r_num14, "Times New Roman", 20.0, False, COLOR_PAGE_NUM)

    # Body
    tb_b14 = s14.shapes.add_textbox(Inches(0.8), Inches(1.4), Inches(11.7), Inches(5.6))
    tf14 = tb_b14.text_frame
    tf14.word_wrap = True

    limitations = [
        ("Static Analysis Only : ", "Analyzes bytecode logic once at deployment; cannot detect subsequent liquidity removals or developer token dumping.\n"),
        ("No DEX Liquidity Tracking : ", "Operates completely blind to decentralized exchange (DEX) liquidity pool reserves, lock durations, and token trade volumes.\n"),
        ("Binary Black-Box Output : ", "Outputs only a generic 'Malicious' or 'Benign' flag without feature-level risk reasoning or a granular 0–100 risk score.\n"),
        ("Single-Chain Ethereum Only : ", "Evaluated exclusively on Ethereum mainnet, leaving booming Layer-2 networks (BSC, Polygon, Arbitrum, Base) unmonitored.\n"),
        ("No Real-Time Mempool Interception : ", "Operates offline after blocks are finalized; cannot intercept pending liquidity removals before confirmation.")
    ]
    for prefix, body in limitations:
        add_bullet_item(tf14, prefix, body, "Times New Roman", 20.0, True, COLOR_PRIMARY, COLOR_BODY)
        p_sp = tf14.add_paragraph()
        p_sp.text = ""

    # =========================================================================
    # SLIDE 15: Review-I: Work Status (hari slide index 13)
    # =========================================================================
    s15 = prs.slides[13]
    for shape in s15.shapes:
        if shape.name == "TextBox 1" and shape.has_text_frame:
            clear_paragraphs(shape.text_frame)
            status_items = [
                ("1. Data Preparation & 13-Feature Engineering — [Status: Completed (100%)]\n", 
                 "Extracted 13 on-chain feature vectors including liquidity lock %, dev allocation %, whale entropy, and buy/sell fee taxes across real-world DeFi exploit datasets (Squid Game, AnubisDAO, SudoRare).\n"),
                ("2. Machine Learning Model Training & Optimization — [Status: Completed (100%)]\n",
                 "Trained Random Forest Champion model alongside Gradient Boosting, SVM, and Logistic Regression with Stratified K-Fold CV; achieved 96.45% accuracy and 0.9645 F1-Score.\n"),
                ("3. Multi-Chain EVM RPC & Bytecode Validation — [Status: Completed (100%)]\n",
                 "Implemented multi-chain RPC telemetry (eth_getCode) across 5 EVM networks (Ethereum, BSC, Polygon, Arbitrum, Base) with FastAPI sub-150ms cached endpoints.\n"),
                ("4. Cyber UI, Explainable AI & PDF Dossier — [Status: Completed (100%)]\n",
                 "Deployed React Cyber UI with SHAP feature waterfall attribution, Honeypot simulator sandbox, and ReportLab PDF security audit generator.\n"),
                ("Remaining for Review-II (~20%):\n",
                 "• Real-Time Mempool WebSocket Listener for pending transaction interception.\n• Automated EVM Bytecode Decompiler for unverified closed-source smart contracts.\n• Complete 5–10 real-world trader testing trials and finalize review documentation.")
            ]
            for prefix, body in status_items:
                is_rem = "Remaining" in prefix
                c_prefix = COLOR_RED if is_rem else COLOR_GREEN
                add_bullet_item(shape.text_frame, prefix, body, "Times New Roman", 18.0, True, c_prefix, COLOR_BODY)
                p_sp = shape.text_frame.add_paragraph()
                p_sp.text = ""
        elif shape.has_text_frame and ("/ 20" in shape.text_frame.text or shape.text_frame.text.strip() == "13"):
            p = clear_paragraphs(shape.text_frame)
            r = p.add_run()
            r.text = "15 / 20"
            set_run_font(r, "Times New Roman", 20.0, False, COLOR_PAGE_NUM)

    # =========================================================================
    # SLIDE 16: Proposed Review-II Modification (hari slide index 14)
    # =========================================================================
    s16 = prs.slides[14]
    for shape in list(s16.shapes):
        if shape.shape_type == MSO_SHAPE_TYPE.PICTURE:
            left, top, width, height = shape.left, shape.top, shape.width, shape.height
            sp = shape._element
            sp.getparent().remove(sp)
            s16.shapes.add_picture("Review2_Modified_Block_Diagram.png", left, top, width, height)
            break
    for shape in s16.shapes:
        if shape.has_text_frame and ("/ 20" in shape.text_frame.text or shape.text_frame.text.strip() in ["14", "17"]):
            p = clear_paragraphs(shape.text_frame)
            r = p.add_run()
            r.text = "16 / 20"
            set_run_font(r, "Times New Roman", 20.0, False, COLOR_PAGE_NUM)

    # =========================================================================
    # SLIDE 17: Review-II Algorithm / Flow chart Modification (hari slide index 15)
    # =========================================================================
    s17 = prs.slides[15]
    for shape in s17.shapes:
        if shape.has_text_frame and ("Step 1" in shape.text_frame.text or "PHASE" in shape.text_frame.text or shape.name == "Text 5"):
            clear_paragraphs(shape.text_frame)
            p1 = shape.text_frame.paragraphs[0]
            r1 = p1.add_run()
            r1.text = "Step 1–5 (Base Paper Flow — Unchanged) :\n"
            set_run_font(r1, "Times New Roman", 19.0, True, COLOR_PRIMARY)
            r1_sub = p1.add_run()
            r1_sub.text = "Multi-Chain RPC Bytecode Check → 13-Feature Extraction → Random Forest Classification → XAI Attribution → Risk Threshold Validation\n\n"
            set_run_font(r1_sub, "Times New Roman", 18.0, False, COLOR_BODY)

            p2 = shape.text_frame.add_paragraph()
            r2 = p2.add_run()
            r2.text = "PHASE-II MODIFIED STEP (New)\n"
            set_run_font(r2, "Times New Roman", 20.0, True, COLOR_RED)

            steps_mod = [
                ("Step 6 (Modified) : ", "Connect WebSocket JSON-RPC filter to node mempool to monitor pending transactions calling removeLiquidity() or tax modifications.\n"),
                ("Step 7 (Modified) : ", "Integrate automated EVM bytecode disassembler to extract CFGs for unverified closed-source smart contracts.\n"),
                ("Step 8 (Modified) : ", "Compute real-time cross-chain liquidity depth and holder distribution entropy across 5 EVM networks.\n"),
                ("Step 9 (Modified) : ", "Execute simulated zero-day buy/sell swaps in an isolated sandbox to detect dynamic transfer fee traps.\n"),
                ("Step 10 (Modified) : ", "Push instant browser alerts and compile cryptographic PDF audit reports before pending attacks confirm on-chain.")
            ]
            for prefix, body in steps_mod:
                add_bullet_item(shape.text_frame, prefix, body, "Times New Roman", 18.0, True, COLOR_RED, COLOR_BODY)
                p_sp = shape.text_frame.add_paragraph()
                p_sp.text = ""
        elif shape.has_text_frame and ("/ 20" in shape.text_frame.text or shape.text_frame.text.strip() == "16"):
            p = clear_paragraphs(shape.text_frame)
            r = p.add_run()
            r.text = "17 / 20"
            set_run_font(r, "Times New Roman", 20.0, False, COLOR_PAGE_NUM)

    # =========================================================================
    # SLIDE 18: Conclusion (hari slide index 16)
    # =========================================================================
    s18 = prs.slides[16]
    for shape in s18.shapes:
        if shape.name == "TextBox 1" and shape.has_text_frame:
            clear_paragraphs(shape.text_frame)
            conclusion_points = [
                "▪ The base paper (CRPWarner) established effective static CFG pattern matching for detecting smart contract rug pulls on Ethereum.",
                "▪ Review-I studied its bytecode analysis pipeline and advanced it with an empirical 13-feature ML model and multi-chain RPC telemetry.",
                "▪ A critical research gap was resolved by connecting static analysis with real-time DEX liquidity pool depth checks and Explainable AI (XAI) transparent attribution.",
                "▪ AEGIS AI achieved 96.45% accuracy and 0.9645 F1-Score on DeFi exploit benchmarks, reducing scan latency from 4.2s to sub-150ms.",
                "▪ Next steps: Complete and validate the real-time mempool listener, automated EVM bytecode decompiler, and conduct 5–10 user usability trials."
            ]
            for pt in conclusion_points:
                p = shape.text_frame.add_paragraph() if shape.text_frame.paragraphs[0].text != "" else shape.text_frame.paragraphs[0]
                r = p.add_run()
                r.text = pt
                set_run_font(r, "Times New Roman", 21.0, False, COLOR_BODY)
                p_sp = shape.text_frame.add_paragraph()
                p_sp.text = ""
        elif shape.has_text_frame and ("/ 20" in shape.text_frame.text or shape.text_frame.text.strip() in ["17", "19"]):
            p = clear_paragraphs(shape.text_frame)
            r = p.add_run()
            r.text = "18 / 20"
            set_run_font(r, "Times New Roman", 20.0, False, COLOR_PAGE_NUM)

    # =========================================================================
    # SLIDE 19: References (hari slide index 17)
    # =========================================================================
    s19 = prs.slides[17]
    for shape in s19.shapes:
        if shape.name == "TextBox 1" and shape.has_text_frame:
            clear_paragraphs(shape.text_frame)
            refs = [
                "[1] Y. Chen, J. Xia, X. Hu, and Y. Liu (2024). CRPWarner: Warning the Risk of Contract-Related Rug Pull in DeFi Smart Contracts. IEEE Transactions on Software Engineering (IEEE TSE), 50(2), 312–328.",
                "[2] J. Xia et al. (2025). Rug Pull Detection on Decentralized Exchange Using Transaction Data. Elsevier Blockchain: Research and Applications, 6(1), 100215.",
                "[3] A. Mazorra, V. Camacho, and M. Beltran (2025). Detecting Rug Pulls in Decentralized Exchanges: The Rise of Meme Coins. Elsevier Blockchain: Research and Applications.",
                "[4] R. Kumar and P. Sharma (2024). Machine Learning for Fraud Detection in Blockchain Transactions. In IEEE ICKECS, pp. 112–117.",
                "[5] L. Zhang et al. (2024). Smart Contract Vulnerability Detection Using Wide and Deep Neural Network. Elsevier Science of Computer Programming, 234, 103088.",
                "[6] S. Farrugia, J. Ellul, and G. Azzopardi (2023). Detection of Illicit Accounts over the Ethereum Network. IEEE Access, 11, 24150–24162.",
                "[7] C. F. Torres, A. K. Baden, and R. State (2021). ConFuzzius: A Hybrid Fuzzer for Smart Contracts. In USENIX Security Symposium, pp. 4145–4162.",
                "[8] I. Permenev et al. (2020). VerX: Automated Safety Verification of Smart Contracts. In ACM SIGSAC Conference on Computer and Communications Security (CCS), pp. 1661–1677.",
                "[9] M. Feist, G. Grieco, and A. Groce (2019). Slither: A Static Analysis Framework for Smart Contracts. In IEEE/ACM International Workshop on Emerging Trends in Software Engineering for Blockchain (WETSEB).",
                "[10] L. Gudgeon et al. (2020). SoK: Decentralized Finance (DeFi) Attacks. In IEEE Symposium on Security and Privacy (S&P)."
            ]
            for ref in refs:
                p = shape.text_frame.add_paragraph() if shape.text_frame.paragraphs[0].text != "" else shape.text_frame.paragraphs[0]
                r = p.add_run()
                r.text = ref
                set_run_font(r, "Times New Roman", 15.0, False, COLOR_BODY)
                p_sp = shape.text_frame.add_paragraph()
                p_sp.text = ""
        elif shape.has_text_frame and ("/ 20" in shape.text_frame.text or shape.text_frame.text.strip() == "18"):
            p = clear_paragraphs(shape.text_frame)
            r = p.add_run()
            r.text = "19 / 20"
            set_run_font(r, "Times New Roman", 20.0, False, COLOR_PAGE_NUM)

    # =========================================================================
    # SLIDE 20: Thank you (hari slide index 18)
    # =========================================================================
    s20 = prs.slides[18]
    # Keep original thank you slide layout
    for shape in s20.shapes:
        if shape.has_text_frame and ("/ 20" in shape.text_frame.text or shape.text_frame.text.strip() == "20"):
            p = clear_paragraphs(shape.text_frame)
            r = p.add_run()
            r.text = "20 / 20"
            set_run_font(r, "Times New Roman", 20.0, False, COLOR_PAGE_NUM)

    # Save presentations
    out_siva_format = "Review_1_Presentation_Siva_Format.pptx"
    prs.save(out_siva_format)
    print(f"Saved {out_siva_format} with {len(prs.slides)} slides.")

    # Also update Review_1_Presentation_Final_Updated.pptx and AEGIS_AI_Review_1_Presentation.pptx
    for target in ["Review_1_Presentation_Final_Updated.pptx", "AEGIS_AI_Review_1_Presentation.pptx"]:
        try:
            shutil.copyfile(out_siva_format, target)
            print(f"Updated {target}")
        except Exception as e:
            print(f"Note: Could not overwrite {target}: {e}")

    # Now re-order slides and export to PDF via PowerPoint COM
    try:
        import win32com.client
        import time
        ppt_app = win32com.client.Dispatch("PowerPoint.Application")
        abs_pptx = os.path.abspath(out_siva_format)
        abs_pdf = os.path.abspath("sundar_review_1.pdf")
        deck = ppt_app.Presentations.Open(abs_pptx, WithWindow=False)

        # Move Slide 3 (System Flow Diagram) to Slide 5
        deck.Slides(3).MoveTo(5)
        # Move Slide 20 (Base Paper Limitations) to Slide 14
        deck.Slides(20).MoveTo(14)

        # Save reordered presentation back to pptx
        deck.Save()
        # FormatType: 32 = ppSaveAsPDF
        deck.SaveAs(abs_pdf, 32)
        deck.Close()
        ppt_app.Quit()

        # Update secondary target files with the reordered PPTX
        for target in ["Review_1_Presentation_Final_Updated.pptx", "AEGIS_AI_Review_1_Presentation.pptx"]:
            try:
                shutil.copyfile(out_siva_format, target)
                print(f"Updated {target}")
            except Exception as e:
                print(f"Note: Could not overwrite {target}: {e}")

        print(f"SUCCESS: Reordered slides and exported {abs_pdf} matching siva_review_1.pdf!")
    except Exception as e:
        print(f"COM Export warning (will check): {e}")

if __name__ == "__main__":
    build_siva_format_presentation()
