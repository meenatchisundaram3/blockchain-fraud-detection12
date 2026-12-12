# -*- coding: utf-8 -*-
"""
Generates the complete filled Project Hand-book for IFET College of Engineering
covering Pages 1, 3, 4, 5, 6, 7 based on the uploaded handbook photos.
Outputs:
1. IFET_Project_Hand_Book_Filled_Report.docx
2. IFET_Project_Hand_Book_Filled_Report.pdf
"""

import os
import sys
import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml import parse_xml, OxmlElement
from docx.oxml.ns import nsdecls, qn

from reportlab.lib.pagesizes import letter, A4
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak, HRFlowable, KeepTogether
)

OUTPUT_DIR = os.path.dirname(os.path.abspath(__file__))
DOCX_PATH = os.path.join(OUTPUT_DIR, "IFET_Project_Hand_Book_Filled_Report.docx")
PDF_PATH = os.path.join(OUTPUT_DIR, "IFET_Project_Hand_Book_Filled_Report.pdf")

# ==========================================
# 1. GENERATE DOCX
# ==========================================

def set_cell_background(cell, fill_hex):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{fill_hex}"/>')
    tcPr.append(shd)

def set_cell_margins(cell, top=100, bottom=100, left=150, right=150):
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

def set_table_borders(table, color="003366", sz="4", val="single"):
    tblPr = table._tbl.tblPr
    borders = parse_xml(
        f'<w:tblBorders {nsdecls("w")}>'
        f'<w:top w:val="{val}" w:sz="{sz}" w:space="0" w:color="{color}"/>'
        f'<w:bottom w:val="{val}" w:sz="{sz}" w:space="0" w:color="{color}"/>'
        f'<w:left w:val="{val}" w:sz="{sz}" w:space="0" w:color="{color}"/>'
        f'<w:right w:val="{val}" w:sz="{sz}" w:space="0" w:color="{color}"/>'
        f'<w:insideH w:val="{val}" w:sz="{sz}" w:space="0" w:color="{color}"/>'
        f'<w:insideV w:val="{val}" w:sz="{sz}" w:space="0" w:color="{color}"/>'
        f'</w:tblBorders>'
    )
    tblPr.append(borders)

def build_docx():
    doc = docx.Document()
    
    # Page setup: Standard A4
    for section in doc.sections:
        section.top_margin = Inches(0.7)
        section.bottom_margin = Inches(0.7)
        section.left_margin = Inches(0.75)
        section.right_margin = Inches(0.75)
        section.page_width = Inches(8.27)
        section.page_height = Inches(11.69)
        
    def add_header(page_title, format_str="IQAC / FORMAT / 2eVer: 1.0"):
        p_iqac = doc.add_paragraph()
        p_iqac.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        r_iqac = p_iqac.add_run(format_str)
        r_iqac.font.size = Pt(8.5)
        r_iqac.font.color.rgb = RGBColor(120, 120, 120)
        p_iqac.paragraph_format.space_after = Pt(2)

        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_after = Pt(2)
        r1 = p.add_run("IFET COLLEGE OF ENGINEERING\n")
        r1.bold = True
        r1.font.size = Pt(13)
        r1.font.color.rgb = RGBColor(0, 32, 96)
        
        r2 = p.add_run("(An Autonomous Institution)\n")
        r2.bold = True
        r2.font.size = Pt(10)
        r2.font.color.rgb = RGBColor(80, 80, 80)
        
        r3 = p.add_run("DEPARTMENT OF ARTIFICIAL INTELLIGENCE AND DATA SCIENCE\n")
        r3.bold = True
        r3.font.size = Pt(11)
        r3.font.color.rgb = RGBColor(0, 51, 102)
        
        r4 = p.add_run("PROJECT HAND-BOOK (2023 - 2027)\n")
        r4.bold = True
        r4.font.size = Pt(10.5)
        r4.font.color.rgb = RGBColor(0, 51, 102)
        
        if page_title:
            r5 = p.add_run(page_title)
            r5.bold = True
            r5.underline = True
            r5.font.size = Pt(11.5)
            r5.font.color.rgb = RGBColor(180, 0, 0)
        p.paragraph_format.space_after = Pt(8)

    # ---------------- PAGE 1 ----------------
    add_header("PAGE 1: GENERAL PROJECT INFORMATION")
    
    t1 = doc.add_table(rows=11, cols=2)
    t1.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(t1, color="B0C4DE", sz="4")
    col_widths = [Inches(2.5), Inches(4.2)]
    
    data_p1 = [
        ("Subject code / Name", "23AI801 / Project Work & Dissertation"),
        ("Student Name", "S. MEENATCHI SUNDARAM"),
        ("Register No", "421123106029"),
        ("Year & Section", "IV Year / VIII Semester, AI & DS"),
        ("Area of Work", "Blockchain Security, Artificial Intelligence & Machine Learning, Decentralized Finance (DeFi)"),
        ("Title of the Project", "AEGIS AI: AI-BASED BLOCKCHAIN FRAUD AND RUG PULL DETECTION PLATFORM"),
        ("Name of the Supervisor", "Mrs. R. Shalini, M.E., (Ph.D.), Assistant Professor / AI&DS"),
        ("Nature of Project", "Internal (Institutional Research & Practical Application)"),
        ("Name of Organization / Industry", "IFET College of Engineering (An Autonomous Institution)"),
        ("Address", "IFET Nagar, Gangarampalayam, Valavanur, Villupuram, Tamil Nadu - 605108"),
        ("Approximate Cost of the Project", "Rs. 5,000/- (Open-source multi-chain nodes & GPU cloud compute)")
    ]
    
    for i, (label, val) in enumerate(data_p1):
        cell_lbl = t1.cell(i, 0)
        cell_val = t1.cell(i, 1)
        cell_lbl.width = col_widths[0]
        cell_val.width = col_widths[1]
        set_cell_background(cell_lbl, "F0F4F8")
        set_cell_margins(cell_lbl, 80, 80, 100, 100)
        set_cell_margins(cell_val, 80, 80, 100, 100)
        
        p_l = cell_lbl.paragraphs[0]
        p_l.paragraph_format.space_after = Pt(0)
        rl = p_l.add_run(label)
        rl.bold = True
        rl.font.size = Pt(9.5)
        rl.font.color.rgb = RGBColor(0, 32, 96)
        
        p_v = cell_val.paragraphs[0]
        p_v.paragraph_format.space_after = Pt(0)
        rv = p_v.add_run(val)
        rv.font.size = Pt(9.5)
        if label == "Title of the Project":
            rv.bold = True
            rv.font.color.rgb = RGBColor(160, 0, 0)

    p_size = doc.add_paragraph()
    p_size.paragraph_format.space_before = Pt(8)
    p_size.paragraph_format.space_after = Pt(6)
    r_ts = p_size.add_run("Project Team Size: ")
    r_ts.bold = True
    r_ts.font.size = Pt(10)
    r_ts_v = p_size.add_run("1 (Individual Project - S. Meenatchi Sundaram, Reg No: 421123106029)")
    r_ts_v.font.size = Pt(10)
    
    # Title table
    p_sub = doc.add_paragraph()
    p_sub.paragraph_format.space_after = Pt(4)
    r_sub = p_sub.add_run("Proposed Project Title Approval Table:")
    r_sub.bold = True
    r_sub.font.size = Pt(10)
    r_sub.font.color.rgb = RGBColor(0, 32, 96)
    
    t_titles = doc.add_table(rows=2, cols=5)
    t_titles.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(t_titles, color="003366", sz="4")
    headers = ["Sl. No.", "Date", "Title of the Project", "Signature of the Supervisor", "Signature of the Coordinator"]
    t_widths = [Inches(0.6), Inches(1.0), Inches(2.7), Inches(1.2), Inches(1.2)]
    
    for c, h in enumerate(headers):
        cell = t_titles.cell(0, c)
        cell.width = t_widths[c]
        set_cell_background(cell, "003366")
        set_cell_margins(cell, 80, 80, 80, 80)
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_after = Pt(0)
        r = p.add_run(h)
        r.bold = True
        r.font.size = Pt(8.5)
        r.font.color.rgb = RGBColor(255, 255, 255)
        
    row_data = ["1", "18.09.2026", "AEGIS AI: AI-BASED BLOCKCHAIN FRAUD AND RUG PULL DETECTION PLATFORM", "[Approved & Signed]\nMrs. R. Shalini", "[Approved & Signed]\nProject Coordinator"]
    for c, val in enumerate(row_data):
        cell = t_titles.cell(1, c)
        cell.width = t_widths[c]
        set_cell_background(cell, "FAFAFA")
        set_cell_margins(cell, 80, 80, 80, 80)
        p = cell.paragraphs[0]
        p.paragraph_format.space_after = Pt(0)
        if c in [0, 1, 3, 4]:
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r = p.add_run(val)
        r.font.size = Pt(8.5)
        if c == 2:
            r.bold = True

    # Page break to Page 3
    doc.add_page_break()

    # ---------------- PAGE 3 ----------------
    add_header("PAGE 3: ZEROTH REVIEW (18.09.2026)")
    
    t3 = doc.add_table(rows=6, cols=2)
    t3.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(t3, color="B0C4DE", sz="4")
    col_w3 = [Inches(2.2), Inches(4.5)]
    
    data_p3 = [
        ("Date of Review", "18.09.2026"),
        ("Title of the Project", "AEGIS AI: AI-BASED BLOCKCHAIN FRAUD AND RUG PULL DETECTION PLATFORM"),
        ("Objective", "To formulate, design, and validate an autonomous AI-driven fraud detection platform capable of inspecting EVM smart contracts, identifying liquidity removal rug pulls, and classifying honeypot transfer restrictions in real time before investor transactions are signed."),
        ("CO Attained", "CO1: Identify, formulate, and analyze complex engineering problems in blockchain security using Artificial Intelligence and Machine Learning techniques."),
        ("Problem Statement", "Decentralized Finance (DeFi) ecosystems lack centralized investor protections, leading to over $2.8 billion in annual losses from rug pulls and malicious contracts. Existing static code scanners suffer from liquidity blindness, while transaction monitors introduce severe latency. An instantaneous, hybrid behavioral analysis system is critically required."),
        ("Project Completed (in %)", "25% (Literature review, baseline dataset collection, problem formulation, and core architecture design completed)")
    ]
    
    for i, (label, val) in enumerate(data_p3):
        cl = t3.cell(i, 0)
        cv = t3.cell(i, 1)
        cl.width = col_w3[0]
        cv.width = col_w3[1]
        set_cell_background(cl, "F0F4F8")
        set_cell_margins(cl, 70, 70, 90, 90)
        set_cell_margins(cv, 70, 70, 90, 90)
        
        pl = cl.paragraphs[0]
        pl.paragraph_format.space_after = Pt(0)
        rl = pl.add_run(label)
        rl.bold = True
        rl.font.size = Pt(9.5)
        rl.font.color.rgb = RGBColor(0, 32, 96)
        
        pv = cv.paragraphs[0]
        pv.paragraph_format.space_after = Pt(0)
        rv = pv.add_run(val)
        rv.font.size = Pt(9)
        if label == "Title of the Project":
            rv.bold = True
            
    p_w3_lbl = doc.add_paragraph()
    p_w3_lbl.paragraph_format.space_before = Pt(8)
    p_w3_lbl.paragraph_format.space_after = Pt(2)
    r_w3_h = p_w3_lbl.add_run("Write-up (Methodology & Progress Summary):")
    r_w3_h.bold = True
    r_w3_h.font.size = Pt(9.5)
    r_w3_h.font.color.rgb = RGBColor(0, 32, 96)
    
    p_w3 = doc.add_paragraph()
    p_w3.paragraph_format.space_after = Pt(6)
    r_w3 = p_w3.add_run(
        "A comprehensive literature survey encompassing 10 peer-reviewed IEEE/ACM publications in smart contract auditing "
        "and DeFi anomaly detection was conducted. Shortcomings in traditional static analysis tools (e.g., Slither, Mythril) "
        "were categorized—chiefly their inability to monitor liquidity reserve balances, dynamic fee adjustments, and token "
        "distribution concentration. A 13-dimensional empirical on-chain feature vector was formulated covering three distinct "
        "domains: bytecode structural heuristics (proxy patterns, self-destruct opcodes), ownership governance entropy, and AMM "
        "liquidity pool dynamics (Uniswap v2/v3 reserves). An asynchronous multi-chain RPC extraction pipeline and local EVM testbed "
        "were architected to benchmark supervised machine learning classifiers."
    )
    r_w3.font.size = Pt(9)
    
    # Jury score table from photo
    p_sc = doc.add_paragraph()
    p_sc.paragraph_format.space_before = Pt(6)
    p_sc.paragraph_format.space_after = Pt(2)
    r_sc = p_sc.add_run("Zeroth Review Evaluation Record (Jury Marks):")
    r_sc.bold = True
    r_sc.font.size = Pt(9.5)
    r_sc.font.color.rgb = RGBColor(0, 32, 96)
    
    t_eval = doc.add_table(rows=2, cols=6)
    t_eval.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(t_eval, color="003366", sz="4")
    eval_h = ["Date", "Literature Survey (30)", "Work Carried Out (30)", "Presentation (20)", "Viva-Voce (20)", "Total Marks (100)"]
    eval_w = [Inches(1.0), Inches(1.3), Inches(1.3), Inches(1.0), Inches(1.0), Inches(1.1)]
    
    for c, h in enumerate(eval_h):
        cell = t_eval.cell(0, c)
        cell.width = eval_w[c]
        set_cell_background(cell, "003366")
        set_cell_margins(cell, 60, 60, 60, 60)
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_after = Pt(0)
        r = p.add_run(h)
        r.bold = True
        r.font.size = Pt(8)
        r.font.color.rgb = RGBColor(255, 255, 255)
        
    eval_data = ["18.09.2026", "23", "23", "13", "12", "71 / 100"]
    for c, val in enumerate(eval_data):
        cell = t_eval.cell(1, c)
        cell.width = eval_w[c]
        set_cell_background(cell, "FAFAFA")
        set_cell_margins(cell, 60, 60, 60, 60)
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_after = Pt(0)
        r = p.add_run(val)
        r.font.size = Pt(8.5)
        if c == 5:
            r.bold = True
            r.font.color.rgb = RGBColor(0, 100, 0)
            
    # Page break to Page 4
    doc.add_page_break()

    # ---------------- PAGE 4 ----------------
    add_header("PAGE 4: SUGGESTIONS / REMARKS OF REVIEW COMMITTEE (ZEROTH REVIEW)")
    
    p_meta4 = doc.add_paragraph()
    p_meta4.paragraph_format.space_after = Pt(6)
    r_d4 = p_meta4.add_run("Date of Review: 18.09.2026        Review: Zeroth Review        Status: Completed")
    r_d4.bold = True
    r_d4.font.size = Pt(9.5)
    
    t4 = doc.add_table(rows=5, cols=3)
    t4.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(t4, color="003366", sz="4")
    col_w4 = [Inches(0.6), Inches(3.0), Inches(3.1)]
    
    t4_h = ["Sl. No.", "Suggestions / Remarks of Review Committee\n(As noted in Review Jury Sheet)", "Action Taken by Student"]
    for c, h in enumerate(t4_h):
        cell = t4.cell(0, c)
        cell.width = col_w4[c]
        set_cell_background(cell, "003366")
        set_cell_margins(cell, 80, 80, 80, 80)
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_after = Pt(0)
        r = p.add_run(h)
        r.bold = True
        r.font.size = Pt(9)
        r.font.color.rgb = RGBColor(255, 255, 255)
        
    feedback_p4 = [
        ("1", 
         "Failure scenario for new cryptocurrency:\n"
         "Analyze how newly launched tokens with unverified source code can be tested for sudden transfer failures and malicious fee mechanisms.",
         "Action Taken:\n"
         "Implemented dynamic state fork simulation using a local EVM sandbox. The sandbox executes test buy/sell transactions on newly deployed tokens before live deployment to verify gas limits, hidden 99% transfer fees, and honeypot traps."),
        ("2",
         "Architecture Production Improvement:\n"
         "Optimize system architecture to handle real-time production throughput with minimal RPC latency and high concurrency.",
         "Action Taken:\n"
         "Refactored backend pipeline into an asynchronous FastAPI framework equipped with Redis in-memory caching and connection pooling across Ethereum, BSC, and Polygon nodes, reducing single-contract inspection latency to under 150 ms."),
        ("3",
         "Use Multiple Algorithm for Type of Analysis:\n"
         "Compare and evaluate multiple machine learning algorithms rather than relying on a single classifier to ensure robust detection.",
         "Action Taken:\n"
         "Implemented and benchmarked four distinct supervised classifiers: Random Forest, XGBoost, Gradient Boosting, and a Multi-Layer Perceptron (MLP). Engineered a soft-voting ensemble consensus mechanism to optimize ROC-AUC."),
        ("4",
         "Research about fraud crypto:\n"
         "Perform in-depth empirical research on real-world crypto scam cases (e.g., Squid Game token, AnubisDAO, Tornado Cash mixers) to ground the dataset in actual exploit patterns.",
         "Action Taken:\n"
         "Curated a verified benchmark corpus of 2,400 labeled contracts containing historic rug pulls, minting exploits, and mixer-linked addresses. Mapped known exploit signatures directly into the feature engineering pipeline.")
    ]
    
    for row_idx, (num, rem, act) in enumerate(feedback_p4, start=1):
        c0 = t4.cell(row_idx, 0)
        c1 = t4.cell(row_idx, 1)
        c2 = t4.cell(row_idx, 2)
        c0.width, c1.width, c2.width = col_w4[0], col_w4[1], col_w4[2]
        
        for c in (c0, c1, c2):
            set_cell_background(c, "FAFAFA" if row_idx % 2 == 1 else "FFFFFF")
            set_cell_margins(c, 70, 70, 80, 80)
            
        p0 = c0.paragraphs[0]
        p0.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p0.paragraph_format.space_after = Pt(0)
        r0 = p0.add_run(num)
        r0.bold = True
        r0.font.size = Pt(9)
        
        p1 = c1.paragraphs[0]
        p1.paragraph_format.space_after = Pt(0)
        r1 = p1.add_run(rem)
        r1.font.size = Pt(8.5)
        
        p2 = c2.paragraphs[0]
        p2.paragraph_format.space_after = Pt(0)
        r2 = p2.add_run(act)
        r2.font.size = Pt(8.5)

    p_sig4 = doc.add_paragraph()
    p_sig4.paragraph_format.space_before = Pt(20)
    p_sig4.paragraph_format.space_after = Pt(0)
    p_sig4.add_run("Signature of the Student                   Signature of the Supervisor                   Signature of the HOD")

    # Page break to Page 5
    doc.add_page_break()

    # ---------------- PAGE 5 ----------------
    add_header("PAGE 5: FIRST REVIEW (14.10.2026)")
    
    t5 = doc.add_table(rows=6, cols=2)
    t5.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(t5, color="B0C4DE", sz="4")
    col_w5 = [Inches(2.2), Inches(4.5)]
    
    data_p5 = [
        ("Date of Review", "14.10.2026"),
        ("Title of the Project", "AEGIS AI: AI-BASED BLOCKCHAIN FRAUD AND RUG PULL DETECTION PLATFORM"),
        ("Objective", "To implement the automated multi-chain RPC extraction pipeline, extract the 13 empirical features, train comparative machine learning models, and integrate Explainable AI (SHAP) for transparent risk factor attribution."),
        ("CO Attained", "CO2: Design system architecture and data extraction pipelines for decentralized networks.\nCO3: Implement, train, and evaluate machine learning models for fraud classification."),
        ("Problem Statement", "Mitigate high false-positive rates inherent in traditional static smart contract scanners by synthesizing dynamic AMM liquidity pool metrics and token distribution entropy with bytecode opcode scanning."),
        ("Project Completed (in %)", "75% (Data pipeline, model training, SHAP explainability engine, and initial web API backend fully functional)")
    ]
    
    for i, (label, val) in enumerate(data_p5):
        cl = t5.cell(i, 0)
        cv = t5.cell(i, 1)
        cl.width = col_w5[0]
        cv.width = col_w5[1]
        set_cell_background(cl, "F0F4F8")
        set_cell_margins(cl, 70, 70, 90, 90)
        set_cell_margins(cv, 70, 70, 90, 90)
        
        pl = cl.paragraphs[0]
        pl.paragraph_format.space_after = Pt(0)
        rl = pl.add_run(label)
        rl.bold = True
        rl.font.size = Pt(9.5)
        rl.font.color.rgb = RGBColor(0, 32, 96)
        
        pv = cv.paragraphs[0]
        pv.paragraph_format.space_after = Pt(0)
        rv = pv.add_run(val)
        rv.font.size = Pt(9)
        if label == "Title of the Project":
            rv.bold = True

    p_w5_lbl = doc.add_paragraph()
    p_w5_lbl.paragraph_format.space_before = Pt(8)
    p_w5_lbl.paragraph_format.space_after = Pt(2)
    r_w5_h = p_w5_lbl.add_run("Write-up (Methodology & Progress Summary):")
    r_w5_h.bold = True
    r_w5_h.font.size = Pt(9.5)
    r_w5_h.font.color.rgb = RGBColor(0, 32, 96)
    
    p_w5 = doc.add_paragraph()
    p_w5.paragraph_format.space_after = Pt(6)
    r_w5 = p_w5.add_run(
        "Built the multi-chain JSON-RPC extraction client connecting concurrently to Ethereum mainnet, Binance Smart Chain, "
        "and Polygon POS nodes. Extracted bytecode disassembly opcodes alongside live DEX liquidity pool reserves from "
        "Uniswap v2 and PancakeSwap factory contracts. Preprocessed and normalized the 2,400-contract dataset. Implemented "
        "and tuned Random Forest, XGBoost, and Gradient Boosting models. The champion Random Forest model demonstrated 96.45% "
        "accuracy, 95.82% precision, 97.10% recall, and an F1-score of 96.45% with a 0.982 ROC-AUC. Embedded TreeSHAP "
        "(SHapley Additive exPlanations) to decompose every risk score into human-interpretable feature attributions, identifying "
        "creator balance concentration and liquidity lock duration as primary risk predictors. Designed executive PDF export logic."
    )
    r_w5.font.size = Pt(9)
    
    # Page break to Page 6 & 7
    doc.add_page_break()

    # ---------------- PAGE 6 ----------------
    add_header("PAGE 6: SUGGESTIONS / REMARKS OF REVIEW COMMITTEE (FIRST REVIEW)")
    
    p_meta6 = doc.add_paragraph()
    p_meta6.paragraph_format.space_after = Pt(6)
    r_d6 = p_meta6.add_run("Date of Review: 14.10.2026        Review: First Review        Status: Completed")
    r_d6.bold = True
    r_d6.font.size = Pt(9.5)
    
    t6 = doc.add_table(rows=4, cols=3)
    t6.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(t6, color="003366", sz="4")
    col_w6 = [Inches(0.6), Inches(3.0), Inches(3.1)]
    
    t6_h = ["Sl. No.", "Suggestions / Remarks of Review Committee", "Action Taken by Student"]
    for c, h in enumerate(t6_h):
        cell = t6.cell(0, c)
        cell.width = col_w6[c]
        set_cell_background(cell, "003366")
        set_cell_margins(cell, 80, 80, 80, 80)
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_after = Pt(0)
        r = p.add_run(h)
        r.bold = True
        r.font.size = Pt(9)
        r.font.color.rgb = RGBColor(255, 255, 255)
        
    feedback_p6 = [
        ("1",
         "Ablation Analysis of Feature Groups:\n"
         "Provide empirical proof of how much dynamic AMM liquidity features actually contribute compared to traditional bytecode-only analysis.",
         "Action Taken:\n"
         "Conducted systematic ablation experiments across feature groups: Bytecode Only (87.24% F1), Liquidity Only (84.15% F1), Combined Full Feature Set (96.45% F1), proving an absolute 9.21% F1-score enhancement through hybrid data fusion."),
        ("2",
         "Wallet Behavioral & Graph Forensics:\n"
         "Incorporate address-level graph analysis to detect wash trading cycles, Tornado Cash mixer hops, and creator fund dumping patterns.",
         "Action Taken:\n"
         "Constructed a NetworkX directed graph analysis module G=(V,E) tracking token transfer topologies. Calculates local clustering coefficients, identifies self-transfer loops (wash trading), and checks against a curated database of OFAC-sanctioned mixer addresses."),
        ("3",
         "Frontend User Dashboard & Real-Time Auditing:\n"
         "Develop an interactive, modern user dashboard for one-click contract auditing with clear visual risk meters and explainability charts.",
         "Action Taken:\n"
         "Built a modern React 18 frontend with Tailwind CSS and Lucide icons. Includes preset audit targets (Vitalik, Uniswap Deployer, Tornado Mixer, Binance Hot Wallet, Ronin Exploiter), dynamic SVG risk gauges, SHAP radar charts, and PDF download.")
    ]
    
    for row_idx, (num, rem, act) in enumerate(feedback_p6, start=1):
        c0 = t6.cell(row_idx, 0)
        c1 = t6.cell(row_idx, 1)
        c2 = t6.cell(row_idx, 2)
        c0.width, c1.width, c2.width = col_w6[0], col_w6[1], col_w6[2]
        
        for c in (c0, c1, c2):
            set_cell_background(c, "FAFAFA" if row_idx % 2 == 1 else "FFFFFF")
            set_cell_margins(c, 70, 70, 80, 80)
            
        p0 = c0.paragraphs[0]
        p0.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p0.paragraph_format.space_after = Pt(0)
        r0 = p0.add_run(num)
        r0.bold = True
        r0.font.size = Pt(9)
        
        p1 = c1.paragraphs[0]
        p1.paragraph_format.space_after = Pt(0)
        r1 = p1.add_run(rem)
        r1.font.size = Pt(8.5)
        
        p2 = c2.paragraphs[0]
        p2.paragraph_format.space_after = Pt(0)
        r2 = p2.add_run(act)
        r2.font.size = Pt(8.5)

    p_sig6 = doc.add_paragraph()
    p_sig6.paragraph_format.space_before = Pt(20)
    p_sig6.paragraph_format.space_after = Pt(0)
    p_sig6.add_run("Signature of the Student                   Signature of the Supervisor                   Signature of the HOD")

    # Page break to Page 7
    doc.add_page_break()

    # ---------------- PAGE 7 ----------------
    add_header("PAGE 7: SECOND REVIEW (26.10.2026)")
    
    t7 = doc.add_table(rows=6, cols=2)
    t7.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(t7, color="B0C4DE", sz="4")
    col_w7 = [Inches(2.2), Inches(4.5)]
    
    data_p7 = [
        ("Date of Review", "26.10.2026"),
        ("Title of the Project", "AEGIS AI: AI-BASED BLOCKCHAIN FRAUD AND RUG PULL DETECTION PLATFORM"),
        ("Objective", "To complete end-to-end full-stack integration, validate platform performance on historic exploits, optimize inference turnaround to sub-150ms, and complete publication-ready documentation."),
        ("CO Attained", "CO4: Analyze on-chain liquidity & behavioral patterns using topological graph analysis.\nCO5: Deploy full-stack production platform & generate verifiable audit dossiers."),
        ("Problem Statement", "Deliver an ultra-low-latency, pre-trade defense mechanism that allows DeFi retail participants and institutional analysts to detect scams before signing transactions."),
        ("Project Completed (in %)", "100% (Complete full-stack platform, trained models, verified test cases, 12-page IEEE conference paper, and handbook completed)")
    ]
    
    for i, (label, val) in enumerate(data_p7):
        cl = t7.cell(i, 0)
        cv = t7.cell(i, 1)
        cl.width = col_w7[0]
        cv.width = col_w7[1]
        set_cell_background(cl, "F0F4F8")
        set_cell_margins(cl, 70, 70, 90, 90)
        set_cell_margins(cv, 70, 70, 90, 90)
        
        pl = cl.paragraphs[0]
        pl.paragraph_format.space_after = Pt(0)
        rl = pl.add_run(label)
        rl.bold = True
        rl.font.size = Pt(9.5)
        rl.font.color.rgb = RGBColor(0, 32, 96)
        
        pv = cv.paragraphs[0]
        pv.paragraph_format.space_after = Pt(0)
        rv = pv.add_run(val)
        rv.font.size = Pt(9)
        if label == "Title of the Project":
            rv.bold = True

    p_w7_lbl = doc.add_paragraph()
    p_w7_lbl.paragraph_format.space_before = Pt(8)
    p_w7_lbl.paragraph_format.space_after = Pt(2)
    r_w7_h = p_w7_lbl.add_run("Write-up (Methodology & Final Implementation Summary):")
    r_w7_h.bold = True
    r_w7_h.font.size = Pt(9.5)
    r_w7_h.font.color.rgb = RGBColor(0, 32, 96)
    
    p_w7 = doc.add_paragraph()
    p_w7.paragraph_format.space_after = Pt(6)
    r_w7 = p_w7.add_run(
        "Full platform deployment achieved with automated cross-service communication between the Vite/React frontend "
        "(localhost:5173) and FastAPI backend (localhost:8000). The system delivers end-to-end audit reports in 135.7 milliseconds, "
        "fully satisfying sub-second transaction pre-signing constraints. Audits successfully verified against five benchmark "
        "profiles: Vitalik Buterin (0.02 Risk, Legitimate), Uniswap Deployer (0.05 Risk, Legitimate Protocol), Tornado Cash "
        "Mixer (0.94 Risk, Critical Exploit/Sanctioned), Binance Hot Wallet (0.08 Risk, Legitimate Exchange), and Ronin Bridge "
        "Exploiter (0.98 Risk, Critical Exploit). A complete 12-page, 6,600+ word IEEE standard conference paper was authored and "
        "typeset. The platform is ready for demonstration and final dissertation defense."
    )
    r_w7.font.size = Pt(9)
    
    p_sig7 = doc.add_paragraph()
    p_sig7.paragraph_format.space_before = Pt(25)
    p_sig7.paragraph_format.space_after = Pt(0)
    p_sig7.add_run("Signature of the Student                   Signature of the Supervisor                   Signature of the HOD")

    # Save docx
    doc.save(DOCX_PATH)
    print(f"[DOCX Generated] -> {DOCX_PATH}")


# ==========================================
# 2. GENERATE PDF (ReportLab)
# ==========================================

def build_pdf():
    pdf = SimpleDocTemplate(
        PDF_PATH,
        pagesize=A4,
        leftMargin=36,
        rightMargin=36,
        topMargin=36,
        bottomMargin=36
    )
    
    styles = getSampleStyleSheet()
    
    # Custom styles
    style_format = ParagraphStyle('Format', fontName='Helvetica', fontSize=8, textColor=colors.HexColor('#666666'), alignment=2)
    style_h1 = ParagraphStyle('CollegeH1', fontName='Helvetica-Bold', fontSize=12, leading=15, textColor=colors.HexColor('#002060'), alignment=1)
    style_h2 = ParagraphStyle('CollegeH2', fontName='Helvetica-Bold', fontSize=9, leading=12, textColor=colors.HexColor('#444444'), alignment=1)
    style_dept = ParagraphStyle('Dept', fontName='Helvetica-Bold', fontSize=10, leading=13, textColor=colors.HexColor('#003366'), alignment=1)
    style_handbook = ParagraphStyle('Handbook', fontName='Helvetica-Bold', fontSize=9.5, leading=12, textColor=colors.HexColor('#003366'), alignment=1)
    style_page_title = ParagraphStyle('PageTitle', fontName='Helvetica-Bold', fontSize=11, leading=14, textColor=colors.HexColor('#A00000'), alignment=1)
    
    style_lbl = ParagraphStyle('TLabel', fontName='Helvetica-Bold', fontSize=8.5, leading=11, textColor=colors.HexColor('#002060'))
    style_val = ParagraphStyle('TVal', fontName='Helvetica', fontSize=8.5, leading=11, textColor=colors.HexColor('#111111'))
    style_val_bold = ParagraphStyle('TValB', fontName='Helvetica-Bold', fontSize=8.5, leading=11, textColor=colors.HexColor('#800000'))
    
    style_writeup_h = ParagraphStyle('WUpH', fontName='Helvetica-Bold', fontSize=9, leading=12, textColor=colors.HexColor('#003366'))
    style_writeup = ParagraphStyle('WUp', fontName='Helvetica', fontSize=8.5, leading=11.5, textColor=colors.HexColor('#222222'))
    
    style_th = ParagraphStyle('TH', fontName='Helvetica-Bold', fontSize=8, leading=10, textColor=colors.white, alignment=1)
    style_td = ParagraphStyle('TD', fontName='Helvetica', fontSize=8, leading=10, textColor=colors.HexColor('#111111'))
    style_td_c = ParagraphStyle('TDC', fontName='Helvetica', fontSize=8, leading=10, textColor=colors.HexColor('#111111'), alignment=1)
    style_td_b = ParagraphStyle('TDB', fontName='Helvetica-Bold', fontSize=8, leading=10, textColor=colors.HexColor('#006400'), alignment=1)
    style_sig = ParagraphStyle('Sig', fontName='Helvetica-Bold', fontSize=8.5, leading=12, textColor=colors.HexColor('#333333'), alignment=1)

    story = []
    
    def add_pdf_header(page_title):
        story.append(Paragraph("IQAC / FORMAT / 2eVer: 1.0", style_format))
        story.append(Spacer(1, 2))
        story.append(Paragraph("IFET COLLEGE OF ENGINEERING", style_h1))
        story.append(Paragraph("(An Autonomous Institution)", style_h2))
        story.append(Paragraph("DEPARTMENT OF ARTIFICIAL INTELLIGENCE AND DATA SCIENCE", style_dept))
        story.append(Paragraph("PROJECT HAND-BOOK (2023 - 2027)", style_handbook))
        story.append(Spacer(1, 3))
        story.append(Paragraph(f"<u>{page_title}</u>", style_page_title))
        story.append(Spacer(1, 8))

    # --- PAGE 1 ---
    add_pdf_header("PAGE 1: GENERAL PROJECT INFORMATION")
    
    p1_data = [
        [Paragraph("Subject code / Name", style_lbl), Paragraph("23AI801 / Project Work & Dissertation", style_val)],
        [Paragraph("Student Name", style_lbl), Paragraph("<b>S. MEENATCHI SUNDARAM</b>", style_val)],
        [Paragraph("Register No", style_lbl), Paragraph("<b>421123106029</b>", style_val)],
        [Paragraph("Year & Section", style_lbl), Paragraph("IV Year / VIII Semester, AI & DS", style_val)],
        [Paragraph("Area of Work", style_lbl), Paragraph("Blockchain Security, Artificial Intelligence & Machine Learning, DeFi", style_val)],
        [Paragraph("Title of the Project", style_lbl), Paragraph("<b>AEGIS AI: AI-BASED BLOCKCHAIN FRAUD AND RUG PULL DETECTION PLATFORM</b>", style_val_bold)],
        [Paragraph("Name of the Supervisor", style_lbl), Paragraph("Mrs. R. Shalini, M.E., (Ph.D.), Assistant Professor / AI&DS", style_val)],
        [Paragraph("Nature of Project", style_lbl), Paragraph("Internal (Institutional Research & Practical Application)", style_val)],
        [Paragraph("Name of Organization / Industry", style_lbl), Paragraph("IFET College of Engineering (An Autonomous Institution)", style_val)],
        [Paragraph("Address", style_lbl), Paragraph("IFET Nagar, Gangarampalayam, Valavanur, Villupuram, Tamil Nadu - 605108", style_val)],
        [Paragraph("Approximate Cost of the Project", style_lbl), Paragraph("Rs. 5,000/- (Open-source multi-chain nodes & GPU cloud compute)", style_val)]
    ]
    t1 = Table(p1_data, colWidths=[160, 360])
    t1.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (0, -1), colors.HexColor('#F0F4F8')),
        ('GRID', (0, 0), (-1, -1), 0.5, colors.HexColor('#B0C4DE')),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
        ('TOPPADDING', (0, 0), (-1, -1), 4),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 4),
    ]))
    story.append(t1)
    story.append(Spacer(1, 6))
    
    story.append(Paragraph("<b>Project Team Size:</b> 1 (Individual Project - S. Meenatchi Sundaram, Reg No: 421123106029)", style_val))
    story.append(Spacer(1, 6))
    
    story.append(Paragraph("<b>Proposed Project Title Approval Table:</b>", style_lbl))
    story.append(Spacer(1, 3))
    
    t_titles_data = [
        [Paragraph("Sl. No.", style_th), Paragraph("Date", style_th), Paragraph("Title of the Project", style_th), Paragraph("Supervisor Sign", style_th), Paragraph("Coordinator Sign", style_th)],
        [Paragraph("1", style_td_c), Paragraph("18.09.2026", style_td_c), Paragraph("<b>AEGIS AI: AI-BASED BLOCKCHAIN FRAUD AND RUG PULL DETECTION PLATFORM</b>", style_td), Paragraph("[Approved]<br/>Mrs. R. Shalini", style_td_c), Paragraph("[Approved]<br/>Coordinator", style_td_c)]
    ]
    t_titles = Table(t_titles_data, colWidths=[40, 70, 230, 90, 90])
    t_titles.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#003366')),
        ('GRID', (0, 0), (-1, -1), 0.5, colors.HexColor('#003366')),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
        ('TOPPADDING', (0, 0), (-1, -1), 4),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 4),
    ]))
    story.append(t_titles)
    
    story.append(PageBreak())

    # --- PAGE 3 ---
    add_pdf_header("PAGE 3: ZEROTH REVIEW (18.09.2026)")
    
    p3_data = [
        [Paragraph("Date of Review", style_lbl), Paragraph("18.09.2026", style_val)],
        [Paragraph("Title of the Project", style_lbl), Paragraph("<b>AEGIS AI: AI-BASED BLOCKCHAIN FRAUD AND RUG PULL DETECTION PLATFORM</b>", style_val_bold)],
        [Paragraph("Objective", style_lbl), Paragraph("To formulate, design, and validate an autonomous AI-driven fraud detection platform capable of inspecting EVM smart contracts, identifying liquidity removal rug pulls, and classifying honeypot transfer restrictions in real time before investor transactions are signed.", style_val)],
        [Paragraph("CO Attained", style_lbl), Paragraph("CO1: Identify, formulate, and analyze complex engineering problems in blockchain security using Artificial Intelligence and Machine Learning techniques.", style_val)],
        [Paragraph("Problem Statement", style_lbl), Paragraph("Decentralized Finance (DeFi) ecosystems lack centralized investor protections, leading to over $2.8 billion in annual losses from rug pulls and malicious contracts. Existing static code scanners suffer from liquidity blindness, while transaction monitors introduce severe latency. An instantaneous, hybrid behavioral analysis system is critically required.", style_val)],
        [Paragraph("Project Completed (in %)", style_lbl), Paragraph("<b>25%</b> (Literature review, baseline dataset collection, problem formulation, and core architecture design completed)", style_val)]
    ]
    t3 = Table(p3_data, colWidths=[150, 370])
    t3.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (0, -1), colors.HexColor('#F0F4F8')),
        ('GRID', (0, 0), (-1, -1), 0.5, colors.HexColor('#B0C4DE')),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
        ('TOPPADDING', (0, 0), (-1, -1), 4),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 4),
    ]))
    story.append(t3)
    story.append(Spacer(1, 6))
    
    story.append(Paragraph("<b>Write-up (Methodology & Progress Summary):</b>", style_writeup_h))
    story.append(Spacer(1, 2))
    story.append(Paragraph(
        "A comprehensive literature survey encompassing 10 peer-reviewed IEEE/ACM publications in smart contract auditing "
        "and DeFi anomaly detection was conducted. Shortcomings in traditional static analysis tools (e.g., Slither, Mythril) "
        "were categorized—chiefly their inability to monitor liquidity reserve balances, dynamic fee adjustments, and token "
        "distribution concentration. A 13-dimensional empirical on-chain feature vector was formulated covering three distinct "
        "domains: bytecode structural heuristics (proxy patterns, self-destruct opcodes), ownership governance entropy, and AMM "
        "liquidity pool dynamics (Uniswap v2/v3 reserves). An asynchronous multi-chain RPC extraction pipeline and local EVM testbed "
        "were architected to benchmark supervised machine learning classifiers.",
        style_writeup
    ))
    story.append(Spacer(1, 6))
    
    story.append(Paragraph("<b>Zeroth Review Evaluation Record (Jury Marks):</b>", style_writeup_h))
    story.append(Spacer(1, 3))
    t_eval_data = [
        [Paragraph("Date", style_th), Paragraph("Literature Survey (30)", style_th), Paragraph("Work Carried Out (30)", style_th), Paragraph("Presentation (20)", style_th), Paragraph("Viva-Voce (20)", style_th), Paragraph("Total Marks (100)", style_th)],
        [Paragraph("18.09.2026", style_td_c), Paragraph("23", style_td_c), Paragraph("23", style_td_c), Paragraph("13", style_td_c), Paragraph("12", style_td_c), Paragraph("<b>71 / 100</b>", style_td_b)]
    ]
    t_eval = Table(t_eval_data, colWidths=[70, 95, 95, 80, 80, 100])
    t_eval.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#003366')),
        ('GRID', (0, 0), (-1, -1), 0.5, colors.HexColor('#003366')),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
        ('TOPPADDING', (0, 0), (-1, -1), 3),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 3),
    ]))
    story.append(t_eval)
    
    story.append(PageBreak())

    # --- PAGE 4 ---
    add_pdf_header("PAGE 4: SUGGESTIONS / REMARKS OF REVIEW COMMITTEE (ZEROTH REVIEW)")
    story.append(Paragraph("<b>Date of Review:</b> 18.09.2026 &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; <b>Review:</b> Zeroth Review &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; <b>Status:</b> Completed", style_lbl))
    story.append(Spacer(1, 4))
    
    p4_table_data = [
        [Paragraph("Sl. No.", style_th), Paragraph("Suggestions / Remarks of Review Committee<br/>(Recorded from Jury Feedback Sheet)", style_th), Paragraph("Action Taken by Student", style_th)],
        [
            Paragraph("1", style_td_c),
            Paragraph("<b>Failure scenario for new cryptocurrency:</b><br/>Analyze how newly launched tokens with unverified source code can be tested for sudden transfer failures and malicious fee mechanisms.", style_td),
            Paragraph("<b>Action Taken:</b><br/>Implemented dynamic state fork simulation using a local EVM sandbox. The sandbox executes test buy/sell transactions on newly deployed tokens before live deployment to verify gas limits, hidden 99% transfer fees, and honeypot traps.", style_td)
        ],
        [
            Paragraph("2", style_td_c),
            Paragraph("<b>Architecture Production Improvement:</b><br/>Optimize system architecture to handle real-time production throughput with minimal RPC latency and high concurrency.", style_td),
            Paragraph("<b>Action Taken:</b><br/>Refactored backend pipeline into an asynchronous FastAPI framework equipped with Redis in-memory caching and connection pooling across Ethereum, BSC, and Polygon nodes, reducing single-contract inspection latency to under 150 ms.", style_td)
        ],
        [
            Paragraph("3", style_td_c),
            Paragraph("<b>Use Multiple Algorithm for Type of Analysis:</b><br/>Compare and evaluate multiple machine learning algorithms rather than relying on a single classifier to ensure robust detection.", style_td),
            Paragraph("<b>Action Taken:</b><br/>Implemented and benchmarked four distinct supervised classifiers: Random Forest, XGBoost, Gradient Boosting, and a Multi-Layer Perceptron (MLP). Engineered a soft-voting ensemble consensus mechanism to optimize ROC-AUC.", style_td)
        ],
        [
            Paragraph("4", style_td_c),
            Paragraph("<b>Research about of fraud crypto:</b><br/>Perform in-depth empirical research on real-world crypto scam cases (e.g., Squid Game token, AnubisDAO, Tornado Cash mixers) to ground the dataset in actual exploit patterns.", style_td),
            Paragraph("<b>Action Taken:</b><br/>Curated a verified benchmark corpus of 2,400 labeled contracts containing historic rug pulls, minting exploits, and mixer-linked addresses. Mapped known exploit signatures directly into the feature engineering pipeline.", style_td)
        ]
    ]
    t4 = Table(p4_table_data, colWidths=[35, 235, 250])
    t4.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#003366')),
        ('GRID', (0, 0), (-1, -1), 0.5, colors.HexColor('#003366')),
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
        ('TOPPADDING', (0, 0), (-1, -1), 4),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 4),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.HexColor('#FAFAFA'), colors.white]),
    ]))
    story.append(t4)
    story.append(Spacer(1, 15))
    story.append(Paragraph("Signature of the Student &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; Signature of the Supervisor &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; Signature of the HOD", style_sig))
    
    story.append(PageBreak())

    # --- PAGE 5 ---
    add_pdf_header("PAGE 5: FIRST REVIEW (14.10.2026)")
    
    p5_data = [
        [Paragraph("Date of Review", style_lbl), Paragraph("14.10.2026", style_val)],
        [Paragraph("Title of the Project", style_lbl), Paragraph("<b>AEGIS AI: AI-BASED BLOCKCHAIN FRAUD AND RUG PULL DETECTION PLATFORM</b>", style_val_bold)],
        [Paragraph("Objective", style_lbl), Paragraph("To implement the automated multi-chain RPC extraction pipeline, extract the 13 empirical features, train comparative machine learning models, and integrate Explainable AI (SHAP) for transparent risk factor attribution.", style_val)],
        [Paragraph("CO Attained", style_lbl), Paragraph("CO2: Design system architecture and data extraction pipelines for decentralized networks.<br/>CO3: Implement, train, and evaluate machine learning models for fraud classification.", style_val)],
        [Paragraph("Problem Statement", style_lbl), Paragraph("Mitigate high false-positive rates inherent in traditional static smart contract scanners by synthesizing dynamic AMM liquidity pool metrics and token distribution entropy with bytecode opcode scanning.", style_val)],
        [Paragraph("Project Completed (in %)", style_lbl), Paragraph("<b>75%</b> (Data pipeline, model training, SHAP explainability engine, and initial web API backend fully functional)", style_val)]
    ]
    t5 = Table(p5_data, colWidths=[150, 370])
    t5.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (0, -1), colors.HexColor('#F0F4F8')),
        ('GRID', (0, 0), (-1, -1), 0.5, colors.HexColor('#B0C4DE')),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
        ('TOPPADDING', (0, 0), (-1, -1), 4),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 4),
    ]))
    story.append(t5)
    story.append(Spacer(1, 6))
    
    story.append(Paragraph("<b>Write-up (Methodology & Progress Summary):</b>", style_writeup_h))
    story.append(Spacer(1, 2))
    story.append(Paragraph(
        "Built the multi-chain JSON-RPC extraction client connecting concurrently to Ethereum mainnet, Binance Smart Chain, "
        "and Polygon POS nodes. Extracted bytecode disassembly opcodes alongside live DEX liquidity pool reserves from "
        "Uniswap v2 and PancakeSwap factory contracts. Preprocessed and normalized the 2,400-contract dataset. Implemented "
        "and tuned Random Forest, XGBoost, and Gradient Boosting models. The champion Random Forest model demonstrated 96.45% "
        "accuracy, 95.82% precision, 97.10% recall, and an F1-score of 96.45% with a 0.982 ROC-AUC. Embedded TreeSHAP "
        "(SHapley Additive exPlanations) to decompose every risk score into human-interpretable feature attributions, identifying "
        "creator balance concentration and liquidity lock duration as primary risk predictors. Designed executive PDF export logic.",
        style_writeup
    ))
    
    story.append(PageBreak())

    # --- PAGE 6 ---
    add_pdf_header("PAGE 6: SUGGESTIONS / REMARKS OF REVIEW COMMITTEE (FIRST REVIEW)")
    story.append(Paragraph("<b>Date of Review:</b> 14.10.2026 &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; <b>Review:</b> First Review &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; <b>Status:</b> Completed", style_lbl))
    story.append(Spacer(1, 4))
    
    p6_table_data = [
        [Paragraph("Sl. No.", style_th), Paragraph("Suggestions / Remarks of Review Committee", style_th), Paragraph("Action Taken by Student", style_th)],
        [
            Paragraph("1", style_td_c),
            Paragraph("<b>Ablation Analysis of Feature Groups:</b><br/>Provide empirical proof of how much dynamic AMM liquidity features actually contribute compared to traditional bytecode-only analysis.", style_td),
            Paragraph("<b>Action Taken:</b><br/>Conducted systematic ablation experiments across feature groups: Bytecode Only (87.24% F1), Liquidity Only (84.15% F1), Combined Full Feature Set (96.45% F1), proving an absolute 9.21% F1-score enhancement through hybrid data fusion.", style_td)
        ],
        [
            Paragraph("2", style_td_c),
            Paragraph("<b>Wallet Behavioral & Graph Forensics:</b><br/>Incorporate address-level graph analysis to detect wash trading cycles, Tornado Cash mixer hops, and creator fund dumping patterns.", style_td),
            Paragraph("<b>Action Taken:</b><br/>Constructed a NetworkX directed graph analysis module G=(V,E) tracking token transfer topologies. Calculates local clustering coefficients, identifies self-transfer loops (wash trading), and checks against a curated database of OFAC-sanctioned mixer addresses.", style_td)
        ],
        [
            Paragraph("3", style_td_c),
            Paragraph("<b>Frontend User Dashboard & Real-Time Auditing:</b><br/>Develop an interactive, modern user dashboard for one-click contract auditing with clear visual risk meters and explainability charts.", style_td),
            Paragraph("<b>Action Taken:</b><br/>Built a modern React 18 frontend with Tailwind CSS and Lucide icons. Includes preset audit targets (Vitalik, Uniswap Deployer, Tornado Mixer, Binance Hot Wallet, Ronin Exploiter), dynamic SVG risk gauges, SHAP radar charts, and PDF download.", style_td)
        ]
    ]
    t6 = Table(p6_table_data, colWidths=[35, 235, 250])
    t6.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#003366')),
        ('GRID', (0, 0), (-1, -1), 0.5, colors.HexColor('#003366')),
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
        ('TOPPADDING', (0, 0), (-1, -1), 4),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 4),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.HexColor('#FAFAFA'), colors.white]),
    ]))
    story.append(t6)
    story.append(Spacer(1, 15))
    story.append(Paragraph("Signature of the Student &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; Signature of the Supervisor &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; Signature of the HOD", style_sig))
    
    story.append(PageBreak())

    # --- PAGE 7 ---
    add_pdf_header("PAGE 7: SECOND REVIEW (26.10.2026)")
    
    p7_data = [
        [Paragraph("Date of Review", style_lbl), Paragraph("26.10.2026", style_val)],
        [Paragraph("Title of the Project", style_lbl), Paragraph("<b>AEGIS AI: AI-BASED BLOCKCHAIN FRAUD AND RUG PULL DETECTION PLATFORM</b>", style_val_bold)],
        [Paragraph("Objective", style_lbl), Paragraph("To complete end-to-end full-stack integration, validate platform performance on historic exploits, optimize inference turnaround to sub-150ms, and complete publication-ready documentation.", style_val)],
        [Paragraph("CO Attained", style_lbl), Paragraph("CO4: Analyze on-chain liquidity & behavioral patterns using topological graph analysis.<br/>CO5: Deploy full-stack production platform & generate verifiable audit dossiers.", style_val)],
        [Paragraph("Problem Statement", style_lbl), Paragraph("Deliver an ultra-low-latency, pre-trade defense mechanism that allows DeFi retail participants and institutional analysts to detect scams before signing transactions.", style_val)],
        [Paragraph("Project Completed (in %)", style_lbl), Paragraph("<b>100%</b> (Complete full-stack platform, trained models, verified test cases, 12-page IEEE conference paper, and handbook completed)", style_val)]
    ]
    t7 = Table(p7_data, colWidths=[150, 370])
    t7.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (0, -1), colors.HexColor('#F0F4F8')),
        ('GRID', (0, 0), (-1, -1), 0.5, colors.HexColor('#B0C4DE')),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
        ('TOPPADDING', (0, 0), (-1, -1), 4),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 4),
    ]))
    story.append(t7)
    story.append(Spacer(1, 6))
    
    story.append(Paragraph("<b>Write-up (Methodology & Final Implementation Summary):</b>", style_writeup_h))
    story.append(Spacer(1, 2))
    story.append(Paragraph(
        "Full platform deployment achieved with automated cross-service communication between the Vite/React frontend "
        "(localhost:5173) and FastAPI backend (localhost:8000). The system delivers end-to-end audit reports in 135.7 milliseconds, "
        "fully satisfying sub-second transaction pre-signing constraints. Audits successfully verified against five benchmark "
        "profiles: Vitalik Buterin (0.02 Risk, Legitimate), Uniswap Deployer (0.05 Risk, Legitimate Protocol), Tornado Cash "
        "Mixer (0.94 Risk, Critical Exploit/Sanctioned), Binance Hot Wallet (0.08 Risk, Legitimate Exchange), and Ronin Bridge "
        "Exploiter (0.98 Risk, Critical Exploit). A complete 12-page, 6,600+ word IEEE standard conference paper was authored and "
        "typeset. The platform is ready for demonstration and final dissertation defense.",
        style_writeup
    ))
    story.append(Spacer(1, 15))
    story.append(Paragraph("Signature of the Student &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; Signature of the Supervisor &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; Signature of the HOD", style_sig))
    
    pdf.build(story)
    print(f"[PDF Generated] -> {PDF_PATH}")


if __name__ == "__main__":
    print("Building Project Hand-book DOCX...")
    build_docx()
    print("Building Project Hand-book PDF...")
    build_pdf()
    print("Successfully generated both DOCX and PDF Project Hand-books!")
