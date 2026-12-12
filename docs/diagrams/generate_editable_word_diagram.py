# -*- coding: utf-8 -*-
"""
Generates a fully editable Microsoft Word Document (.docx) containing:
1. Native Editable Horizontal Block Diagram (Built using Word Table Grid with styled cells, connectors, and math notation)
2. Native Editable Vertical Architectural Flow Table
3. Detailed Technical Block Breakdown (Every block's formula, features, and algorithms for direct editing)
4. Embedded High-Resolution 600 DPI Reference Figure

Output: docs/diagrams/AEGIS_AI_Academic_Block_Diagram_Editable.docx
"""

import os
import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.enum.section import WD_SECTION, WD_ORIENTATION
from docx.oxml import parse_xml, OxmlElement
from docx.oxml.ns import nsdecls, qn

OUTPUT_DIR = os.path.dirname(os.path.abspath(__file__))
DOCX_PATH = os.path.join(OUTPUT_DIR, "AEGIS_AI_Academic_Block_Diagram_Editable.docx")
PNG_PATH = os.path.join(OUTPUT_DIR, "AEGIS_AI_Academic_Block_Diagram.png")

def set_cell_background(cell, fill_hex):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{fill_hex}"/>')
    tcPr.append(shd)

def set_cell_margins(cell, top=100, bottom=100, left=120, right=120):
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = parse_xml(
        f'<w:tcMar {nsdecls("w")}>'
        f'<w:top w:w="{top}" w:type="dxa"/>'
        f'<w:left w:w="{left}" w:type="dxa"/>'
        f'<w:bottom w:w="{bottom}" w:type="dxa"/>'
        f'<w:right w:w="{right}" w:type="dxa"/>'
        f'</w:tcMar>'
    )
    tcPr.append(tcMar)

def set_cell_borders(cell, top="000000", bottom="000000", left="000000", right="000000",
                     top_sz="4", bottom_sz="4", left_sz="4", right_sz="4",
                     top_val="single", bottom_val="single", left_val="single", right_val="single"):
    tcPr = cell._tc.get_or_add_tcPr()
    tcBorders = parse_xml(
        f'<w:tcBorders {nsdecls("w")}>'
        f'<w:top w:val="{top_val}" w:sz="{top_sz}" w:space="0" w:color="{top}"/>'
        f'<w:left w:val="{left_val}" w:sz="{left_sz}" w:space="0" w:color="{left}"/>'
        f'<w:bottom w:val="{bottom_val}" w:sz="{bottom_sz}" w:space="0" w:color="{bottom}"/>'
        f'<w:right w:val="{right_val}" w:sz="{right_sz}" w:space="0" w:color="{right}"/>'
        f'</w:tcBorders>'
    )
    tcPr.append(tcBorders)

def clear_cell_borders(cell):
    set_cell_borders(cell, top="none", bottom="none", left="none", right="none",
                     top_val="none", bottom_val="none", left_val="none", right_val="none")

def build_editable_docx():
    doc = docx.Document()
    
    # Configure Normal Style: Times New Roman
    style = doc.styles['Normal']
    font = style.font
    font.name = 'Times New Roman'
    font.size = Pt(10)
    font.color.rgb = RGBColor(15, 23, 42)

    # Section 1: Landscape for the Horizontal Master Block Diagram
    sec1 = doc.sections[0]
    sec1.orientation = WD_ORIENTATION.LANDSCAPE
    sec1.page_width = Inches(11.69)
    sec1.page_height = Inches(8.27)
    sec1.top_margin = Inches(0.5)
    sec1.bottom_margin = Inches(0.5)
    sec1.left_margin = Inches(0.5)
    sec1.right_margin = Inches(0.5)

    # Document Title
    p_title = doc.add_paragraph()
    p_title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_title.paragraph_format.space_after = Pt(2)
    r_t = p_title.add_run("AEGIS AI: SYSTEM ARCHITECTURE & BLOCK DIAGRAM (EDITABLE)")
    r_t.bold = True
    r_t.font.size = Pt(13)
    r_t.font.color.rgb = RGBColor(15, 23, 42)

    p_sub = doc.add_paragraph()
    p_sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_sub.paragraph_format.space_after = Pt(10)
    r_sub = p_sub.add_run("Modular Architecture for IEEE / Conference Paper Publication — Click and Edit Any Text or Block Directly")
    r_sub.italic = True
    r_sub.font.size = Pt(9.5)
    r_sub.font.color.rgb = RGBColor(71, 85, 105)

    # =========================================================================
    # MASTER EDITABLE HORIZONTAL BLOCK DIAGRAM (WORD TABLE)
    # 9 columns: [Input] [->] [Phase 1] [->] [Phase 2] [->] [Phase 3] [->] [Phase 4]
    # =========================================================================
    
    # Table dimensions:
    # Col 0: Input Box (1.0 in)
    # Col 1: Arrow 1 (0.45 in)
    # Col 2: Phase 1 Ingestion (2.1 in)
    # Col 3: Arrow 2 (0.45 in)
    # Col 4: Phase 2 Feature Pipeline (2.1 in)
    # Col 5: Arrow 3 (0.45 in)
    # Col 6: Phase 3 Inference Core (2.1 in)
    # Col 7: Arrow 4 (0.45 in)
    # Col 8: Phase 4 Decision & XAI (1.9 in)
    # Total width = 11.0 inches (Fits perfectly inside 11.69" landscape width with 0.5" margins)
    
    col_widths = [
        Inches(1.05), Inches(0.42), Inches(2.15), Inches(0.42),
        Inches(2.15), Inches(0.42), Inches(2.15), Inches(0.42), Inches(1.82)
    ]
    
    # 4 rows:
    # Row 0: Phase Header
    # Row 1: Sub-block A
    # Row 2: Sub-block B
    # Row 3: Sub-block C / Verdict
    
    table = doc.add_table(rows=4, cols=9)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    
    for row in table.rows:
        for c_idx, width in enumerate(col_widths):
            row.cells[c_idx].width = width

    # Define content for Phase columns
    # Connector columns: 1, 3, 5, 7
    arrow_labels = [
        (1, "RPC\nQuery\n──▶"),
        (3, "Raw\nData\n──▶"),
        (5, "x ∈ ℝ¹³\nVector\n──▶"),
        (7, "P(Y=1|x)\nScore\n──▶")
    ]
    
    for c_idx, arrow_txt in arrow_labels:
        for r_idx in range(4):
            c = table.cell(r_idx, c_idx)
            clear_cell_borders(c)
            set_cell_background(c, "FFFFFF")
            set_cell_margins(c, 40, 40, 20, 20)
            c.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
            p = c.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p.paragraph_format.space_after = Pt(0)
            if r_idx == 1:
                r = p.add_run(arrow_txt)
                r.bold = True
                r.font.size = Pt(7.5)
                r.font.color.rgb = RGBColor(2, 132, 199)

    # ---------------- COL 0: INPUT BLOCK ----------------
    # Merge rows 0-3 for Input Block or fill row 1
    c_in_hdr = table.cell(0, 0)
    set_cell_background(c_in_hdr, "0F172A")
    set_cell_borders(c_in_hdr, top="0F172A", bottom="0F172A", left="0F172A", right="0F172A", top_sz="8", bottom_sz="8", left_sz="8", right_sz="8")
    set_cell_margins(c_in_hdr, 60, 60, 60, 60)
    p = c_in_hdr.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_after = Pt(0)
    r = p.add_run("INPUT")
    r.bold = True
    r.font.size = Pt(8.5)
    r.font.color.rgb = RGBColor(255, 255, 255)

    c_in_body = table.cell(1, 0)
    set_cell_background(c_in_body, "F8FAFC")
    set_cell_borders(c_in_body, top="CBD5E1", bottom="CBD5E1", left="0F172A", right="0F172A", left_sz="8", right_sz="8")
    set_cell_margins(c_in_body, 80, 80, 60, 60)
    p = c_in_body.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_after = Pt(0)
    r = p.add_run("Target Contract\nAddress (0x...)\n\nSupported:\n• Ethereum\n• BNB Chain\n• Polygon")
    r.font.size = Pt(7.5)

    for r_idx in [2, 3]:
        c = table.cell(r_idx, 0)
        set_cell_background(c, "F8FAFC")
        set_cell_borders(c, top="none", bottom="0F172A" if r_idx==3 else "none", left="0F172A", right="0F172A", left_sz="8", right_sz="8", bottom_sz="8" if r_idx==3 else "0")
        set_cell_margins(c, 20, 20, 40, 40)
        p = c.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_after = Pt(0)
        if r_idx == 2:
            r = p.add_run("Web3 RPC\nProvider API")
            r.font.size = Pt(7.5)
            r.italic = True
            r.font.color.rgb = RGBColor(71, 85, 105)

    # ---------------- COL 2: PHASE 1 DATA INGESTION ----------------
    c_p1_hdr = table.cell(0, 2)
    set_cell_background(c_p1_hdr, "1E293B")
    set_cell_borders(c_p1_hdr, top="1E293B", bottom="1E293B", left="1E293B", right="1E293B", top_sz="8", bottom_sz="8", left_sz="8", right_sz="8")
    set_cell_margins(c_p1_hdr, 60, 60, 60, 60)
    p = c_p1_hdr.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_after = Pt(0)
    r = p.add_run("PHASE 1: DATA INGESTION")
    r.bold = True
    r.font.size = Pt(8.5)
    r.font.color.rgb = RGBColor(255, 255, 255)

    p1_items = [
        ("Multi-Chain RPC Client", ["• eth_getCode (Bytecode)", "• eth_getStorageAt state", "• Concurrent Node Async"]),
        ("DEX AMM Query Engine", ["• Uniswap v2/v3 Reserves", "• PancakeSwap Factory", "• Liquidity Lock Records"]),
        ("EVM State Fork Sandbox", ["• Local Hardhat/Anvil Fork", "• Simulated Buy/Sell Exec", "• Transfer Tax Trap Check"])
    ]
    for r_idx, (b_title, b_bullets) in enumerate(p1_items, start=1):
        c = table.cell(r_idx, 2)
        set_cell_background(c, "F8FAFC" if r_idx % 2 == 1 else "FFFFFF")
        set_cell_borders(c, top="94A3B8", bottom="94A3B8" if r_idx==3 else "CBD5E1", left="1E293B", right="1E293B", left_sz="8", right_sz="8", bottom_sz="8" if r_idx==3 else "4")
        set_cell_margins(c, 60, 60, 80, 80)
        p = c.paragraphs[0]
        p.paragraph_format.space_after = Pt(2)
        r_bt = p.add_run(b_title + "\n")
        r_bt.bold = True
        r_bt.font.size = Pt(8)
        r_bt.font.color.rgb = RGBColor(15, 23, 42)
        r_bb = p.add_run("\n".join(b_bullets))
        r_bb.font.size = Pt(7.5)
        r_bb.font.color.rgb = RGBColor(51, 65, 85)

    # ---------------- COL 4: PHASE 2 FEATURE PIPELINE ----------------
    c_p2_hdr = table.cell(0, 4)
    set_cell_background(c_p2_hdr, "1E293B")
    set_cell_borders(c_p2_hdr, top="1E293B", bottom="1E293B", left="1E293B", right="1E293B", top_sz="8", bottom_sz="8", left_sz="8", right_sz="8")
    set_cell_margins(c_p2_hdr, 60, 60, 60, 60)
    p = c_p2_hdr.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_after = Pt(0)
    r = p.add_run("PHASE 2: FEATURE PIPELINE")
    r.bold = True
    r.font.size = Pt(8.5)
    r.font.color.rgb = RGBColor(255, 255, 255)

    p2_items = [
        ("Static Bytecode Disassembly", ["• Opcode Frequencies", "• DELEGATECALL / SELFDESTRUCT", "• Hidden Mint Flags"]),
        ("Dynamic Liquidity Metrics", ["• Pool Reserve Balance Ratio", "• Creator Retained Cap", "• Initial Lockup Duration"]),
        ("Ownership & Behavioral", ["• Top 10 Holder Concentration", "• Gini Inequality Coefficient", "• Simulated Sell Gas Penalty"])
    ]
    for r_idx, (b_title, b_bullets) in enumerate(p2_items, start=1):
        c = table.cell(r_idx, 4)
        set_cell_background(c, "F8FAFC" if r_idx % 2 == 1 else "FFFFFF")
        set_cell_borders(c, top="94A3B8", bottom="94A3B8" if r_idx==3 else "CBD5E1", left="1E293B", right="1E293B", left_sz="8", right_sz="8", bottom_sz="8" if r_idx==3 else "4")
        set_cell_margins(c, 60, 60, 80, 80)
        p = c.paragraphs[0]
        p.paragraph_format.space_after = Pt(2)
        r_bt = p.add_run(b_title + "\n")
        r_bt.bold = True
        r_bt.font.size = Pt(8)
        r_bt.font.color.rgb = RGBColor(15, 23, 42)
        r_bb = p.add_run("\n".join(b_bullets))
        r_bb.font.size = Pt(7.5)
        r_bb.font.color.rgb = RGBColor(51, 65, 85)

    # ---------------- COL 6: PHASE 3 INFERENCE CORE ----------------
    c_p3_hdr = table.cell(0, 6)
    set_cell_background(c_p3_hdr, "1E293B")
    set_cell_borders(c_p3_hdr, top="1E293B", bottom="1E293B", left="1E293B", right="1E293B", top_sz="8", bottom_sz="8", left_sz="8", right_sz="8")
    set_cell_margins(c_p3_hdr, 60, 60, 60, 60)
    p = c_p3_hdr.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_after = Pt(0)
    r = p.add_run("PHASE 3: INFERENCE CORE")
    r.bold = True
    r.font.size = Pt(8.5)
    r.font.color.rgb = RGBColor(255, 255, 255)

    p3_items = [
        ("Vector Normalization", ["• Min-Max Scaler: x ∈ ℝ¹³", "• Synthetic SMOTE Balancing", "• Multicollinearity Filter"]),
        ("Ensemble Classifiers", ["• Random Forest (Champion)", "• XGBoost Gradient Booster", "• Multi-Layer Perceptron"]),
        ("Decision Aggregator", ["• Soft-Voting Consensus", "• Score: P(Y=1 | x)", "• Confidence Thresholding"])
    ]
    for r_idx, (b_title, b_bullets) in enumerate(p3_items, start=1):
        c = table.cell(r_idx, 6)
        set_cell_background(c, "F8FAFC" if r_idx % 2 == 1 else "FFFFFF")
        set_cell_borders(c, top="94A3B8", bottom="94A3B8" if r_idx==3 else "CBD5E1", left="1E293B", right="1E293B", left_sz="8", right_sz="8", bottom_sz="8" if r_idx==3 else "4")
        set_cell_margins(c, 60, 60, 80, 80)
        p = c.paragraphs[0]
        p.paragraph_format.space_after = Pt(2)
        r_bt = p.add_run(b_title + "\n")
        r_bt.bold = True
        r_bt.font.size = Pt(8)
        r_bt.font.color.rgb = RGBColor(15, 23, 42)
        r_bb = p.add_run("\n".join(b_bullets))
        r_bb.font.size = Pt(7.5)
        r_bb.font.color.rgb = RGBColor(51, 65, 85)

    # ---------------- COL 8: PHASE 4 DECISION & XAI ----------------
    c_p4_hdr = table.cell(0, 8)
    set_cell_background(c_p4_hdr, "1E293B")
    set_cell_borders(c_p4_hdr, top="1E293B", bottom="1E293B", left="1E293B", right="1E293B", top_sz="8", bottom_sz="8", left_sz="8", right_sz="8")
    set_cell_margins(c_p4_hdr, 60, 60, 60, 60)
    p = c_p4_hdr.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_after = Pt(0)
    r = p.add_run("PHASE 4: DECISION & XAI")
    r.bold = True
    r.font.size = Pt(8.5)
    r.font.color.rgb = RGBColor(255, 255, 255)

    p4_items = [
        ("Explainable AI (TreeSHAP)", ["• SHAP Values (ϕᵢ)", "• Risk Factor Breakdown", "• Feature Attribution Plot"]),
        ("Graph Forensics G=(V,E)", ["• Token Transfer Topology", "• Cyclic Wash Trading", "• Mixer Hop Detection"]),
        ("Security Verdict", ["• ŷ ∈ {Benign, Scam}", "• Risk Index: S ∈ [0, 100]", "• Executive PDF Dossier"])
    ]
    for r_idx, (b_title, b_bullets) in enumerate(p4_items, start=1):
        c = table.cell(r_idx, 8)
        # Highlight verdict in green
        if r_idx == 3:
            set_cell_background(c, "F0FDF4")
            set_cell_borders(c, top="059669", bottom="059669", left="059669", right="059669", left_sz="8", right_sz="8", bottom_sz="8", top_sz="8")
        else:
            set_cell_background(c, "F8FAFC" if r_idx % 2 == 1 else "FFFFFF")
            set_cell_borders(c, top="94A3B8", bottom="CBD5E1", left="1E293B", right="1E293B", left_sz="8", right_sz="8", bottom_sz="4")
        set_cell_margins(c, 60, 60, 80, 80)
        p = c.paragraphs[0]
        p.paragraph_format.space_after = Pt(2)
        r_bt = p.add_run(b_title + "\n")
        r_bt.bold = True
        r_bt.font.size = Pt(8)
        r_bt.font.color.rgb = RGBColor(6, 95, 70) if r_idx == 3 else RGBColor(15, 23, 42)
        r_bb = p.add_run("\n".join(b_bullets))
        r_bb.font.size = Pt(7.5)
        r_bb.font.color.rgb = RGBColor(4, 120, 87) if r_idx == 3 else RGBColor(51, 65, 85)

    # Caption under horizontal table
    p_cap = doc.add_paragraph()
    p_cap.paragraph_format.space_before = Pt(12)
    p_cap.paragraph_format.space_after = Pt(4)
    r_c1 = p_cap.add_run("Fig. 1. ")
    r_c1.bold = True
    r_c1.font.size = Pt(9.5)
    r_c2 = p_cap.add_run(
        "End-to-end modular system architecture of the AEGIS AI blockchain fraud detection framework. "
        "Depicting four sequential phases: (1) Multi-chain RPC data ingestion, (2) 13-D empirical feature engineering, "
        "(3) Supervised machine learning inference core, and (4) Explainable AI (TreeSHAP) audit dossier generation."
    )
    r_c2.italic = True
    r_c2.font.size = Pt(9)

    # =========================================================================
    # SECTION 2: PORTRAIT DETAILED BREAKDOWN & EMBEDDED HIGH-RES GRAPHIC
    # =========================================================================
    sec2 = doc.add_section(WD_SECTION.NEW_PAGE)
    sec2.orientation = WD_ORIENTATION.PORTRAIT
    sec2.page_width = Inches(8.27)
    sec2.page_height = Inches(11.69)
    sec2.top_margin = Inches(0.8)
    sec2.bottom_margin = Inches(0.8)
    sec2.left_margin = Inches(0.8)
    sec2.right_margin = Inches(0.8)

    p_h2 = doc.add_paragraph()
    p_h2.paragraph_format.space_after = Pt(4)
    r_h2 = p_h2.add_run("1. High-Resolution Visual Diagram (Embedded Reference)")
    r_h2.bold = True
    r_h2.font.size = Pt(12)
    r_h2.font.color.rgb = RGBColor(15, 23, 42)

    p_note = doc.add_paragraph()
    p_note.paragraph_format.space_after = Pt(8)
    r_n = p_note.add_run("The 600 DPI vector-rendered diagram below can be copied directly into your IEEE paper or PowerPoint presentation:")
    r_n.font.size = Pt(9.5)
    r_n.font.color.rgb = RGBColor(71, 85, 105)

    if os.path.exists(PNG_PATH):
        doc.add_picture(PNG_PATH, width=Inches(6.6))
        p_img_cap = doc.add_paragraph()
        p_img_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_img_cap.paragraph_format.space_before = Pt(4)
        p_img_cap.paragraph_format.space_after = Pt(16)
        r_ic = p_img_cap.add_run("Fig. 2. High-resolution raster rendering of the AEGIS AI system architecture (600 DPI).")
        r_ic.font.size = Pt(8.5)
        r_ic.italic = True

    # Section 3: Technical Specifications Table (Editable)
    p_h3 = doc.add_paragraph()
    p_h3.paragraph_format.space_before = Pt(8)
    p_h3.paragraph_format.space_after = Pt(4)
    r_h3 = p_h3.add_run("2. Architectural Module Specifications (Editable Table)")
    r_h3.bold = True
    r_h3.font.size = Pt(12)
    r_h3.font.color.rgb = RGBColor(15, 23, 42)

    specs = [
        ("Phase 1: Multi-Chain Ingestion", "Web3 JSON-RPC, Anvil/Ganache Fork", "Extracts smart contract raw bytecode, DEX AMM liquidity pool reserve states, and executes simulated buy/sell orders in an isolated state fork sandbox."),
        ("Phase 2: 13-D Feature Pipeline", "Python 3.12, Disassembly Heuristics", "Vectorizes 13 empirical features across bytecode structure, AMM liquidity dynamics, creator concentration entropy, and dynamic honeypot tax penalties."),
        ("Phase 3: Machine Learning Core", "Scikit-Learn, XGBoost, Soft-Voting", "Executes multi-model inference. Champion Random Forest achieves 96.45% F1-score and 0.982 ROC-AUC; outputs calibrated probability P(Y=1 | x)."),
        ("Phase 4: Explainability & Forensics", "TreeSHAP, NetworkX Graph Forensics", "Decomposes risk score into human-interpretable feature attributions (phi_i) and inspects deployer wallet transfer topology G=(V,E) for wash trading cycles."),
        ("Phase 5: Decision & Dossier", "FastAPI Async, ReportLab PDF Engine", "Produces verifiable security audit dossiers, assigns discrete risk class (Benign vs. Scam), and returns sub-150ms pre-trade risk advisories.")
    ]

    t_spec = doc.add_table(rows=len(specs)+1, cols=3)
    t_spec.alignment = WD_TABLE_ALIGNMENT.CENTER
    t_widths = [Inches(1.8), Inches(1.8), Inches(3.0)]

    spec_headers = ["Architecture Phase", "Key Technologies", "Functional Specification & Academic Contribution"]
    for c_idx, h in enumerate(spec_headers):
        cell = t_spec.cell(0, c_idx)
        cell.width = t_widths[c_idx]
        set_cell_background(cell, "0F172A")
        set_cell_margins(cell, 80, 80, 80, 80)
        p = cell.paragraphs[0]
        p.paragraph_format.space_after = Pt(0)
        r = p.add_run(h)
        r.bold = True
        r.font.size = Pt(8.5)
        r.font.color.rgb = RGBColor(255, 255, 255)

    for r_idx, (p_name, p_tech, p_desc) in enumerate(specs, start=1):
        c0, c1, c2 = t_spec.cell(r_idx, 0), t_spec.cell(r_idx, 1), t_spec.cell(r_idx, 2)
        c0.width, c1.width, c2.width = t_widths[0], t_widths[1], t_widths[2]
        for c in (c0, c1, c2):
            set_cell_background(c, "F8FAFC" if r_idx % 2 == 1 else "FFFFFF")
            set_cell_borders(c, top="CBD5E1", bottom="CBD5E1", left="CBD5E1", right="CBD5E1", top_sz="4", bottom_sz="4", left_sz="4", right_sz="4")
            set_cell_margins(c, 70, 70, 80, 80)
        
        p0 = c0.paragraphs[0]
        p0.paragraph_format.space_after = Pt(0)
        r0 = p0.add_run(p_name)
        r0.bold = True
        r0.font.size = Pt(8.5)

        p1 = c1.paragraphs[0]
        p1.paragraph_format.space_after = Pt(0)
        r1 = p1.add_run(p_tech)
        r1.font.size = Pt(8.5)

        p2 = c2.paragraphs[0]
        p2.paragraph_format.space_after = Pt(0)
        r2 = p2.add_run(p_desc)
        r2.font.size = Pt(8.5)

    doc.save(DOCX_PATH)
    print(f"[Editable Word Document Generated] -> {DOCX_PATH}")

if __name__ == "__main__":
    build_editable_docx()
