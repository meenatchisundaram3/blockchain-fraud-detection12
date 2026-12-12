import pptx
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.enum.shapes import MSO_SHAPE_TYPE
import os
import shutil

COLOR_PRIMARY = RGBColor(0x10, 0x28, 0x41)   # Dark navy
COLOR_BODY = RGBColor(0x1F, 0x2A, 0x33)      # Charcoal
COLOR_BLUE = RGBColor(0x00, 0x70, 0xC0)      # Header accent blue
COLOR_GREEN = RGBColor(0x0E, 0x7C, 0x7B)     # Completed teal/green
COLOR_RED = RGBColor(0xC0, 0x20, 0x2D)       # Highlight red
COLOR_RED_DARK = RGBColor(0xC0, 0x00, 0x00)  # Dark red for modified items
COLOR_PAGE_NUM = RGBColor(0x5A, 0x65, 0x70)  # Subdued gray
COLOR_WHITE = RGBColor(0xFF, 0xFF, 0xFF)

def set_run_font(run, font_name="Times New Roman", size_pt=24.0, bold=False, color=None):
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
    # remove any extra paragraphs
    for p in tf.paragraphs[1:]:
        p_elem = p._p
        p_elem.getparent().remove(p_elem)
    return tf.paragraphs[0]

def add_styled_paragraph(tf, text, font_name="Times New Roman", size_pt=24.0, bold=False, color=None, align=None, prefix_bold=None):
    if len(tf.paragraphs) == 1 and tf.paragraphs[0].text == "":
        p = tf.paragraphs[0]
    else:
        p = tf.add_paragraph()
    
    if align:
        p.alignment = align
        
    if prefix_bold and text.startswith(prefix_bold):
        rest = text[len(prefix_bold):]
        r1 = p.add_run()
        r1.text = prefix_bold
        set_run_font(r1, font_name, size_pt, True, color)
        if rest:
            r2 = p.add_run()
            r2.text = rest
            set_run_font(r2, font_name, size_pt, bold, color)
    else:
        r = p.add_run()
        r.text = text
        set_run_font(r, font_name, size_pt, bold, color)
    return p

def replace_image_in_slide(slide, old_shape_name, new_image_path):
    for shape in list(slide.shapes):
        if shape.shape_type == MSO_SHAPE_TYPE.PICTURE or shape.name == old_shape_name:
            left, top, width, height = shape.left, shape.top, shape.width, shape.height
            sp = shape._element
            sp.getparent().remove(sp)
            slide.shapes.add_picture(new_image_path, left, top, width, height)
            return True
    return False

def generate_presentation():
    src_path = "hari.pptx"
    out_path = "Review_1_Presentation_Final.pptx"
    
    # Load base template
    prs = pptx.Presentation(src_path)
    print(f"Loaded {src_path} with {len(prs.slides)} slides.")
    
    # ==================== SLIDE 1 ====================
    # Title Slide
    s1 = prs.slides[0]
    # Shape 1: DEPARTMENT OF ARTIFICIAL INTELLIGENCE AND DATA SCIENCE (TextBox 5)
    # Shape 6: SUBJECT CODE : 23EC8701 (TextBox 10)
    # Shape 7: PROJECT TITLE : FACTORY MIND () -> Update to AEGIS AI (TextBox 11)
    # Shape 5: Name : Krishnahari I \n Reg.No (421123106024) -> Update (TextBox 9)
    # Shape 4: SUPERVISOR : -> Update supervisor text (TextBox 8)
    for shape in s1.shapes:
        if shape.has_text_frame:
            txt = shape.text_frame.text
            if "PROJECT TITLE" in txt:
                p = clear_paragraphs(shape.text_frame)
                p.alignment = PP_ALIGN.CENTER
                r = p.add_run()
                r.text = "PROJECT TITLE : AEGIS AI: AI-BASED BLOCKCHAIN FRAUD AND RUG PULL DETECTION PLATFORM"
                set_run_font(r, "Times New Roman", 24.0, True, None)
            elif "Krishnahari" in txt or "Reg.No" in txt:
                p0 = clear_paragraphs(shape.text_frame)
                r0 = p0.add_run()
                r0.text = "Name : S. Meenatchi Sundaram"
                set_run_font(r0, "Times New Roman", 24.0, True, None)
                p1 = shape.text_frame.add_paragraph()
                r1 = p1.add_run()
                r1.text = "Reg.No (421123106029)"
                set_run_font(r1, "Times New Roman", 24.0, True, None)
            elif "SUPERVISOR" in txt:
                # Let's format SUPERVISOR cleanly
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

    # ==================== SLIDE 2 ====================
    # Instruction to the students - Already perfect, keep 100% as is
    
    # ==================== SLIDE 3 ====================
    # Presentation Outline - Keep exact outline items
    
    # ==================== SLIDE 4 ====================
    # Introduction
    s4 = prs.slides[3]
    for shape in s4.shapes:
        if shape.name == "TextBox 1" and shape.has_text_frame:
            clear_paragraphs(shape.text_frame)
            intro_points = [
                "Decentralized Finance (DeFi) platforms process billions of dollars in daily transactions across Ethereum and EVM-compatible blockchains without centralized intermediary oversight.",
                "Malicious developers exploit this permissionless autonomy through contract-level rug pulls, hidden mint backdoors, dynamic fee inflation, and liquidity draining exploits ($2.8B+ stolen annually).",
                "Existing detection tools rely on static heuristic linters or standalone wallet analysis in isolation, lacking real-time cross-chain bytecode verification and Explainable AI (XAI) transparent scoring.",
                "AEGIS AI unifies multi-chain EVM RPC telemetry, 13-feature on-chain behavioral extraction, and Random Forest machine learning into an automated sub-second risk intelligence system.",
                "Target Users: DeFi investors, decentralized exchanges (DEXs), smart contract auditors, and regulatory blockchain compliance analysts."
            ]
            for pt in intro_points:
                add_styled_paragraph(shape.text_frame, pt, "Times New Roman", 24.0, False, None, PP_ALIGN.JUSTIFY)
                # add blank spacing paragraph
                p_blank = shape.text_frame.add_paragraph()
                p_blank.text = ""

    # ==================== SLIDE 5 ====================
    # Problem Statement & Objectives
    s5 = prs.slides[4]
    for shape in s5.shapes:
        if "Rectangle" in shape.name and shape.has_text_frame:
            clear_paragraphs(shape.text_frame)
            p = shape.text_frame.paragraphs[0]
            r = p.add_run()
            r.text = "Design an automated, real-time blockchain fraud and rug pull detection system that evaluates smart contract bytecode and on-chain liquidity dynamics across EVM networks, providing explainable risk scores before capital is drained."
            set_run_font(r, "Times New Roman", 24.0, False, None)
        elif shape.name == "Text 5" and shape.has_text_frame:
            clear_paragraphs(shape.text_frame)
            
            p1 = add_styled_paragraph(shape.text_frame, "Review -I Objective (completed — 75%):", "Times New Roman", 21.0, True, COLOR_GREEN)
            p2 = add_styled_paragraph(shape.text_frame, "Extract 13 on-chain feature vectors, implement multi-chain EVM RPC bytecode validation (eth_getCode), train Random Forest champion model achieving 96.45% accuracy, and deploy Cyber UI with XAI SHAP waterfall visualizer.", "Times New Roman", 21.0, False, None)
            
            p3 = add_styled_paragraph(shape.text_frame, "Review-II Objective (proposed — remaining 25%):", "Times New Roman", 21.0, True, COLOR_RED)
            p4 = add_styled_paragraph(shape.text_frame, "Integrate real-time WebSocket Mempool transaction listener to intercept pending liquidity removal calls and build automated EVM opcode decompiler for unverified contracts.", "Times New Roman", 21.0, False, None)

    # ==================== SLIDE 6 ====================
    # Literature Survey (1 of 2)
    s6 = prs.slides[5]
    for shape in s6.shapes:
        if shape.has_table:
            table = shape.table
            papers_part1 = [
                ("Chen et al. (2024)", "CRPWarner: Warning Risk of Contract-Related Rug Pulls", "Static Bytecode Analysis + CFG Traversal", "91.8% Precision on malicious functions", "No liquidity lock or wallet behavior tracking"),
                ("Xia et al. (2025)", "Rug Pull Detection on DEX Using Transaction Data", "Time-window feature extraction + RF", "Early prediction in first 24 hours", "Uniswap V3 specific; ignores contract code"),
                ("Mazorra et al. (2025)", "Detecting Rug Pulls in DEXs: Meme Coins", "Checksum fingerprinting + Gradient Boost", ">98% detection on meme coins", "Checksums easily evaded by code obfuscation"),
                ("Kumar & Sharma (2024)", "ML for Fraud Detection in Blockchain Transactions", "Random Forest / SVM / Isolation Forest", "98.2% Accuracy on transaction anomalies", "Generic transaction fraud; not DeFi specific"),
                ("Zhang et al. (2024)", "Smart Contract Vulnerability Using Wide & Deep NN", "Wide & Deep Neural Network on Opcodes", "Outperforms static vulnerability detectors", "Targets reentrancy, misses liquidity exit scams"),
            ]
            for row_idx, paper in enumerate(papers_part1, start=1):
                for col_idx, text in enumerate(paper):
                    cell = table.cell(row_idx, col_idx)
                    p = clear_paragraphs(cell.text_frame)
                    r = p.add_run()
                    r.text = text
                    font_size = 14.0 if col_idx == 1 else 20.0
                    set_run_font(r, "Times New Roman", font_size, False, None)

    # ==================== SLIDE 7 ====================
    # Literature Survey (2 of 2)
    s7 = prs.slides[6]
    for shape in s7.shapes:
        if shape.has_table:
            table = shape.table
            papers_part2 = [
                ("Farrugia et al. (2023)", "Detection of Illicit Accounts on Ethereum", "XGBoost on EOA transaction histories", "High detection on illicit wallets", "Misses factory-deployed smart contract traps"),
                ("Torres et al. (2021)", "ConFuzzius: Hybrid Fuzzer for Smart Contracts", "Evolutionary Fuzzing + Taint Analysis", "High coverage of critical Solidity bugs", "Computationally heavy (several minutes per contract)"),
                ("Permenev et al. (2020)", "VerX: Safety Verification of Smart Contracts", "Automated Temporal Logic Prover", "Proves functional invariants mathematically", "Requires custom formal specifications"),
                ("Feist et al. (2019)", "Slither: A Static Analysis Framework", "Static Intermediate Representation SSA", "Fast AST linting across Solidity files", "High false positive rate; no ML scoring"),
                ("Gudgeon et al. (2020)", "SoK: Decentralized Finance (DeFi) Attacks", "Comprehensive Taxonomy of DeFi Exploits", "Systematized flash loans and oracle bugs", "Descriptive survey; no detection implementation"),
            ]
            for row_idx, paper in enumerate(papers_part2, start=1):
                for col_idx, text in enumerate(paper):
                    cell = table.cell(row_idx, col_idx)
                    p = clear_paragraphs(cell.text_frame)
                    r = p.add_run()
                    r.text = text
                    font_size = 14.0 if col_idx == 1 else 20.0
                    set_run_font(r, "Times New Roman", font_size, False, None)

    # ==================== SLIDE 8 ====================
    # Literature Summary
    s8 = prs.slides[7]
    for shape in s8.shapes:
        if shape.name == "TextBox 1" and shape.has_text_frame:
            clear_paragraphs(shape.text_frame)
            sum_points = [
                "Existing studies apply static AST analysis, symbolic execution, fuzzing, and machine learning heuristics to detect smart contract vulnerabilities and abnormal transactions.",
                "Static code analyzers (e.g. Slither, CRPWarner) inspect bytecode logic but operate in isolation from real-time decentralized exchange (DEX) liquidity pool states and token holder dynamics.",
                "Machine learning models on transaction data achieve high anomaly detection accuracy, but produce black-box probability scores without Explainable AI (XAI) feature attribution.",
                "Research Gap: Limited integration of multi-chain EVM RPC bytecode verification, live on-chain liquidity pool analytics, machine learning classification, and Explainable AI (XAI) within a unified real-time fraud defense platform."
            ]
            for pt in sum_points:
                add_styled_paragraph(shape.text_frame, pt, "Times New Roman", 24.0, False, None)
                p_blank = shape.text_frame.add_paragraph()
                p_blank.text = ""

    # ==================== SLIDE 9 ====================
    # Research Gap Identified
    s9 = prs.slides[8]
    gap_texts = [
        "Limited liquidity pool tracking across decentralized exchanges, leaving analyzers blind to sudden liquidity removals and timelock evasions.",
        "Black-box scoring outputs scalar probabilities without Explainable AI (SHAP / waterfall attribution) to justify why a token was flagged.",
        "Single-chain isolation restricts existing tools to Ethereum mainnet, leaving booming Layer-2 networks (BSC, Polygon, Arbitrum, Base) unprotected.",
        "Post-exploit detection latency flags attacks only after blocks finalize, missing real-time mempool pending transaction interception."
    ]
    gap_shapes = ["Text 5", "Text 8", "Text 11", "Text 14"]
    for s_name, gap_text in zip(gap_shapes, gap_texts):
        for shape in s9.shapes:
            if shape.name == s_name and shape.has_text_frame:
                clear_paragraphs(shape.text_frame)
                p = shape.text_frame.paragraphs[0]
                r = p.add_run()
                r.text = gap_text
                set_run_font(r, "Times New Roman", 24.0, False, None)

    # ==================== SLIDE 10 ====================
    # Base Paper Overview
    s10 = prs.slides[9]
    for shape in s10.shapes:
        if shape.has_table:
            table = shape.table
            base_overview = [
                ("Authors /Journal /Year", "Y. Chen, J. Xia, X. Hu, & Y. Liu — IEEE Transactions on Software Engineering (IEEE TSE, 2024)"),
                ("Title of the paper ", "CRPWarner: Warning the Risk of Contract-Related Rug Pull in DeFi Smart Contracts"),
                ("Objectives ", "Extract Control Flow Graphs (CFGs) from EVM bytecode to detect 3 malicious rug pull patterns: Hidden Transfer Fee Traps, Owner-Only Withdraw Overrides, and Fake Burning."),
                ("Methodology  ", "EVM Bytecode Disassembly + Basic Block Partitioning + CFG Traversal + Static Vulnerability Rule Checking")
            ]
            for row_idx, (k, v) in enumerate(base_overview):
                cell_k = table.cell(row_idx, 0)
                p_k = clear_paragraphs(cell_k.text_frame)
                r_k = p_k.add_run()
                r_k.text = k
                set_run_font(r_k, "Times New Roman", 20.0, False, None)
                
                cell_v = table.cell(row_idx, 1)
                p_v = clear_paragraphs(cell_v.text_frame)
                r_v = p_v.add_run()
                r_v.text = v
                set_run_font(r_v, "Times New Roman", 20.0, False, None)

    # ==================== SLIDE 11 ====================
    # Base Paper Methodology
    s11 = prs.slides[10]
    # Replace diagram
    replace_image_in_slide(s11, "Picture 11", "Base_Paper_Methodology.png")
    for shape in s11.shapes:
        if shape.name == "Shape 20" and shape.has_text_frame:
            clear_paragraphs(shape.text_frame)
            p = shape.text_frame.paragraphs[0]
            r = p.add_run()
            r.text = "Static Bytecode & Control Flow Graph (CFG) Analysis"
            set_run_font(r, "Times New Roman", 28.0, True, None)
        elif shape.name == "Text 22" and shape.has_text_frame:
            clear_paragraphs(shape.text_frame)
            p = shape.text_frame.paragraphs[0]
            r = p.add_run()
            r.text = "Smart Contract Bytecode → Opcode Disassembly → Basic Block Construction → Control Flow Graph (CFG) Traversal → Malicious Pattern Matching → Rug Pull Risk Classification"
            set_run_font(r, "Times New Roman", 24.0, False, None)

    # ==================== SLIDE 12 ====================
    # Base Paper Algorithm/Flow chart
    s12 = prs.slides[11]
    for shape in s12.shapes:
        if shape.name == "TextBox 1" and shape.has_text_frame:
            clear_paragraphs(shape.text_frame)
            algo_steps = [
                ("Step 1: ", "Acquire verified smart contract EVM bytecode and Solidity source from Etherscan API."),
                ("Step 2: ", "Parse raw binary bytecode into sequential opcodes (PUSH, JUMP, SLOAD, SSTORE) and isolate runtime code."),
                ("Step 3: ", "Partition opcode sequence into basic code blocks demarcated by JUMP and JUMPI jump targets."),
                ("Step 4: ", "Construct directed Control Flow Graph (CFG) representing inter-block execution branching."),
                ("Step 5: ", "Traverse CFG paths to inspect state-variable write permissions (SSTORE) and caller privilege checks."),
                ("Step 6: ", "Match graph against 3 exploit patterns: Fee modification traps, unconstrained owner withdrawals, and fake burns."),
                ("Step 7: ", "Flag contracts violating security invariants as Malicious and generate static diagnostic report.")
            ]
            for step_prefix, step_body in algo_steps:
                p = shape.text_frame.add_paragraph() if shape.text_frame.paragraphs[0].text != "" else shape.text_frame.paragraphs[0]
                r1 = p.add_run()
                r1.text = step_prefix
                set_run_font(r1, "Times New Roman", 20.0, True, None)
                r2 = p.add_run()
                r2.text = step_body
                set_run_font(r2, "Times New Roman", 20.0, False, None)
                p_blank = shape.text_frame.add_paragraph()
                p_blank.text = ""

    # ==================== SLIDE 13 ====================
    # Base Paper Results
    s13 = prs.slides[12]
    for shape in s13.shapes:
        if shape.has_table:
            table = shape.table
            base_results = [
                ("Metric", "Result"),
                ("Dataset Size", "12,480 Smart Contracts"),
                ("Precision", "91.80%"),
                ("Recall", "89.40%"),
                ("F1-Score", "90.60%"),
            ]
            for row_idx, (m, r_val) in enumerate(base_results):
                cell_m = table.cell(row_idx, 0)
                p_m = clear_paragraphs(cell_m.text_frame)
                r_m = p_m.add_run()
                r_m.text = m
                set_run_font(r_m, "Times New Roman", 24.0, row_idx == 0, None)
                
                cell_r = table.cell(row_idx, 1)
                p_r = clear_paragraphs(cell_r.text_frame)
                r_r = p_r.add_run()
                r_r.text = r_val
                set_run_font(r_r, "Times New Roman", 24.0, row_idx == 0, None)

    # ==================== SLIDE 14 ====================
    # Review-I: Work Status
    s14 = prs.slides[13]
    for shape in s14.shapes:
        if shape.name == "TextBox 1" and shape.has_text_frame:
            clear_paragraphs(shape.text_frame)
            status_items = [
                ("1. Data Preparation & 13-Feature Engineering — [Status: Completed]\n", 
                 "[Describe: Extracted 13 on-chain feature vectors including liquidity lock %, dev allocation %, whale entropy, and buy/sell fee taxes across real-world DeFi exploit datasets (Squid Game, AnubisDAO, SudoRare).]"),
                ("2. Machine Learning Classification & Optimization — [Status: Completed]\n",
                 "[Describe: Trained Random Forest Champion model alongside Gradient Boosting, SVM, and Logistic Regression with Stratified K-Fold CV; achieved 96.45% accuracy and 0.9645 F1-Score.]"),
                ("3. Multi-Chain EVM RPC & Bytecode Validation — [Status: Completed]\n",
                 "[Describe: Implemented multi-chain RPC telemetry (eth_getCode) across 5 EVM networks (Ethereum, BSC, Polygon, Arbitrum, Base) with FastAPI sub-150ms cached endpoints.]"),
                ("4. Cyber UI, XAI Waterfall & Executive PDF Dossier — [Status: Completed]\n",
                 "[Describe: Deployed React Cyber UI with SHAP feature waterfall attribution, Honeypot simulator sandbox, and ReportLab PDF security audit generator.]")
            ]
            for head, desc in status_items:
                p = shape.text_frame.add_paragraph() if shape.text_frame.paragraphs[0].text != "" else shape.text_frame.paragraphs[0]
                r1 = p.add_run()
                r1.text = head
                set_run_font(r1, "Times New Roman", 20.0, True, None)
                r2 = p.add_run()
                r2.text = desc
                set_run_font(r2, "Times New Roman", 20.0, False, None)
                p_blank = shape.text_frame.add_paragraph()
                p_blank.text = ""
                
            p_rem_head = shape.text_frame.add_paragraph()
            r_rem_head = p_rem_head.add_run()
            r_rem_head.text = "Remaining for Review-II:"
            set_run_font(r_rem_head, "Times New Roman", 24.0, True, COLOR_RED_DARK)
            
            p_rem_body = shape.text_frame.add_paragraph()
            r_rem_body = p_rem_body.add_run()
            r_rem_body.text = "     [Real-Time Mempool Listener → Bytecode Decompiler → Cross-Chain Routing → Zero-Day Protection]     "
            set_run_font(r_rem_body, "Times New Roman", 20.0, False, None)

    # ==================== SLIDE 15 ====================
    # Proposed Review-II Modification
    s15 = prs.slides[14]
    replace_image_in_slide(s15, "Picture 5", "Review2_Modified_Block_Diagram.png")

    # ==================== SLIDE 16 ====================
    # Review-II Algorithm /Flow chart Modification
    s16 = prs.slides[15]
    for shape in s16.shapes:
        if shape.name == "TextBox 1" and shape.has_text_frame:
            clear_paragraphs(shape.text_frame)
            p = shape.text_frame.paragraphs[0]
            r1 = p.add_run()
            r1.text = "Step 1–5 (Base Paper Flow): "
            set_run_font(r1, "Times New Roman", 24.0, True, None)
            r2 = p.add_run()
            r2.text = "Multi-Chain RPC Bytecode Check → 13-Feature Extraction → Random Forest Classification → XAI Attribution → Risk Threshold Validation"
            set_run_font(r2, "Times New Roman", 24.0, False, None)
        elif shape.name == "Text 6" and shape.has_text_frame:
            clear_paragraphs(shape.text_frame)
            mod_steps = [
                ("Step 6 (Modified): ", "Connect WebSocket JSON-RPC filter to node mempool to monitor pending transactions calling removeLiquidity() or tax modifications."),
                ("Step 7 (Modified): ", "Integrate automated EVM bytecode disassembler to extract CFGs for unverified closed-source smart contracts."),
                ("Step 8 (Modified): ", "Compute real-time cross-chain liquidity depth and holder distribution entropy across 5 EVM networks."),
                ("Step 9 (Modified): ", "Execute simulated EVM buy/sell swaps in sandbox environment to detect zero-day transfer fee traps."),
                ("Step 10 (Modified): ", "Generate dynamic Explainable AI SHAP waterfall charts and cryptographic PDF audit reports.")
            ]
            for step_head, step_desc in mod_steps:
                p = shape.text_frame.add_paragraph() if shape.text_frame.paragraphs[0].text != "" else shape.text_frame.paragraphs[0]
                r1 = p.add_run()
                r1.text = step_head
                set_run_font(r1, "Times New Roman", 22.0, True, COLOR_RED_DARK)
                r2 = p.add_run()
                r2.text = step_desc
                set_run_font(r2, "Times New Roman", 22.0, False, None)

    # ==================== SLIDE 17 ====================
    # Conclusion
    s17 = prs.slides[16]
    for shape in s17.shapes:
        if shape.name == "TextBox 1" and shape.has_text_frame:
            clear_paragraphs(shape.text_frame)
            conc_points = [
                "▪ The base paper (CRPWarner) established effective static CFG pattern matching for detecting smart contract rug pulls on Ethereum.",
                "▪ Review-I studied its bytecode analysis pipeline and advanced it with an empirical 13-feature ML model and multi-chain RPC telemetry.",
                "▪ A critical research gap was resolved by connecting static analysis with real-time DEX liquidity pool depth checks and Explainable AI (XAI) transparent attribution.",
                "▪ AEGIS AI achieved 96.45% accuracy and 0.9645 F1-Score on DeFi exploit benchmarks, reducing scan latency from 4.2s to sub-150ms.",
                "▪ Next step: Complete and validate the real-time mempool listener, automated EVM bytecode decompiler, and cross-chain routing workflow."
            ]
            for pt in conc_points:
                add_styled_paragraph(shape.text_frame, pt, "Times New Roman", 24.0, False, None)
                p_blank = shape.text_frame.add_paragraph()
                p_blank.text = ""

    # ==================== SLIDE 18 ====================
    # References
    s18 = prs.slides[17]
    for shape in s18.shapes:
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
                add_styled_paragraph(shape.text_frame, ref, "Times New Roman", 15.0, False, None)
                p_blank = shape.text_frame.add_paragraph()
                p_blank.text = ""

    # ==================== SLIDE 19 ====================
    # Thank you - Already perfect, keep 100% as is

    target_names = [
        "AEGIS_AI_Review_1_Presentation.pptx",
        "Review_1_Presentation_Final_Updated.pptx",
        "Review_1_Presentation_Final.pptx",
        "Review_1_Presentation.pptx"
    ]
    
    saved_paths = []
    # First save to main new file
    prs.save("AEGIS_AI_Review_1_Presentation.pptx")
    saved_paths.append("AEGIS_AI_Review_1_Presentation.pptx")
    
    for target in target_names[1:]:
        try:
            shutil.copyfile("AEGIS_AI_Review_1_Presentation.pptx", target)
            saved_paths.append(target)
            print(f"Successfully saved {target}")
        except Exception as e:
            print(f"Note: Could not overwrite {target} (likely open in PowerPoint): {e}")

    print(f"\nCompleted! Generated presentations: {saved_paths}")

if __name__ == "__main__":
    generate_presentation()

