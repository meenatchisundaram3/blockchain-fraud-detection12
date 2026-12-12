# -*- coding: utf-8 -*-
"""
AEGIS AI - Exact IEEE A4 Conference Document Generator
Generates:
1. docs/reports/AEGIS_AI_IEEE_A4_Conference_Paper.docx (Editable IEEE A4 2-Column Word Document)
2. docs/reports/AEGIS_AI_IEEE_A4_Conference_Paper.pdf (True Two-Column IEEE A4 PDF matching conference-template-a4.pdf)
"""

import os
import sys
import re

import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.section import WD_SECTION
from docx.oxml import OxmlElement
from docx.oxml.ns import qn, nsdecls
from docx.oxml import parse_xml

from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import (
    BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer, Table, TableStyle, Preformatted,
    NextPageTemplate, FrameBreak, PageBreak, HRFlowable
)
from reportlab.pdfgen import canvas

OUTPUT_DIR = os.path.dirname(os.path.abspath(__file__))
DOCX_PATH = os.path.join(OUTPUT_DIR, "AEGIS_AI_IEEE_A4_Conference_Paper.docx")
PDF_PATH = os.path.join(OUTPUT_DIR, "AEGIS_AI_IEEE_A4_Conference_Paper.pdf")
MD_PATH = os.path.join(OUTPUT_DIR, "AEGIS_AI_IEEE_Research_Paper.md")

# A4 dimensions in points
A4_WIDTH = 595.32
A4_HEIGHT = 841.92

def sanitize_xml(text):
    if not text:
        return ""
    # Filter out characters outside XML 1.0 valid ranges
    return "".join(ch for ch in text if ch in ('\n', '\r', '\t') or (0x20 <= ord(ch) <= 0xD7FF) or (0xE000 <= ord(ch) <= 0xFFFD) or (0x10000 <= ord(ch) <= 0x10FFFF))


class IEEENumberedCanvas(canvas.Canvas):
    """Numbered canvas to add running IEEE conference headers, footers, and page numbers."""
    def __init__(self, *args, **kwargs):
        super(IEEENumberedCanvas, self).__init__(*args, **kwargs)
        self._saved_page_states = []

    def showPage(self):
        self._saved_page_states.append(dict(self.__dict__))
        self._startPage()

    def save(self):
        num_pages = len(self._saved_page_states)
        for state in self._saved_page_states:
            self.__dict__.update(state)
            self.draw_page_decorations(num_pages)
            super(IEEENumberedCanvas, self).showPage()
        super(IEEENumberedCanvas, self).save()

    def draw_page_decorations(self, page_count):
        self.saveState()
        self.setFont("Times-Roman", 8)
        self.setFillColor(colors.HexColor("#475569"))

        # Top IEEE Notice (all pages)
        if self._pageNumber == 1:
            self.drawString(45, 805, "XXX-X-XXXX-XXXX-X/XX/$XX.00 ©2026 IEEE")
        else:
            self.drawString(45, 805, "IEEE TRANSACTIONS ON INFORMATION FORENSICS AND SECURITY — RESEARCH MANUSCRIPT")
            self.setStrokeColor(colors.HexColor("#cbd5e1"))
            self.setLineWidth(0.5)
            self.line(45, 798, 550, 798)

        # Bottom Footer
        self.setStrokeColor(colors.HexColor("#cbd5e1"))
        self.setLineWidth(0.5)
        self.line(45, 38, 550, 38)

        left_footer = "AEGIS AI: Autonomous Multi-Tier Blockchain Fraud and Rug Pull Detection Platform"
        right_footer = f"Page {self._pageNumber} of {page_count}"
        self.drawString(45, 26, left_footer)
        self.drawRightString(550, 26, right_footer)
        self.drawCentredString(297.66, 16, "S. Meenatchi Sundaram (Reg. No: 421123106029) | IFET College of Engineering")

        self.restoreState()


# ==============================================================================
# 1. BUILD IEEE A4 TWO-COLUMN WORD DOCUMENT (.DOCX)
# ==============================================================================
def create_ieee_docx():
    print(f"[DOCX] Creating IEEE A4 Two-Column Word Document at {DOCX_PATH}...")
    doc = docx.Document()

    # Section 1: Page Setup (A4: 210 x 297 mm = 8.27 x 11.69 inches)
    sec1 = doc.sections[0]
    sec1.page_width = Inches(8.27)
    sec1.page_height = Inches(11.69)
    sec1.top_margin = Inches(0.75)
    sec1.bottom_margin = Inches(0.75)
    sec1.left_margin = Inches(0.63)
    sec1.right_margin = Inches(0.63)

    normal_style = doc.styles['Normal']
    normal_style.font.name = 'Times New Roman'
    normal_style.font.size = Pt(10)
    normal_style.font.color.rgb = RGBColor(15, 23, 42)

    # Top Notice
    p_top = doc.add_paragraph()
    r_not = p_top.add_run(sanitize_xml("XXX-X-XXXX-XXXX-X/XX/$XX.00 ©2026 IEEE | IEEE CONFERENCE TEMPLATE"))
    r_not.font.size = Pt(8)
    r_not.font.color.rgb = RGBColor(100, 116, 139)

    # Title
    p_title = doc.add_paragraph()
    p_title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_title.paragraph_format.space_before = Pt(6)
    p_title.paragraph_format.space_after = Pt(12)
    r_title = p_title.add_run(sanitize_xml("AEGIS AI: Multi-Tier Autonomous Framework for Real-Time Blockchain Fraud, Rug Pull, and Smart Contract Anomaly Detection Using Multi-Chain Machine Learning Ensembles and Topological Graph Forensics"))
    r_title.font.size = Pt(20)
    r_title.bold = True

    # Authors Table (2 Columns Centered)
    author_table = doc.add_table(rows=1, cols=2)
    author_table.alignment = docx.enum.table.WD_TABLE_ALIGNMENT.CENTER
    col_w = Inches(3.4)
    for col in author_table.columns:
        col.width = col_w

    cell1 = author_table.cell(0, 0)
    p_a1 = cell1.paragraphs[0]
    p_a1.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r1 = p_a1.add_run(sanitize_xml("S. Meenatchi Sundaram\n"))
    r1.bold = True
    r1.font.size = Pt(10)
    r2 = p_a1.add_run(sanitize_xml("Dept. of Artificial Intelligence & Data Science\nIFET College of Engineering (Autonomous)\nVillupuram, Tamil Nadu, India\nmeenatchisundaram3@gmail.com\nReg No: 421123106029"))
    r2.font.size = Pt(9)

    cell2 = author_table.cell(0, 1)
    p_a2 = cell2.paragraphs[0]
    p_a2.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r_b1 = p_a2.add_run(sanitize_xml("Mrs. R. Shalini\n"))
    r_b1.bold = True
    r_b1.font.size = Pt(10)
    r_b2 = p_a2.add_run(sanitize_xml("Assistant Professor, Dept. of AI & DS\nIFET College of Engineering (Autonomous)\nVillupuram, Tamil Nadu, India\nshalini.aids@ifet.ac.in\nSupervisor"))
    r_b2.font.size = Pt(9)

    # Section 2: Two-Column Continuous Section Break
    sec2 = doc.add_section(WD_SECTION.CONTINUOUS)
    sec2.top_margin = Inches(0.75)
    sec2.bottom_margin = Inches(0.75)
    sec2.left_margin = Inches(0.63)
    sec2.right_margin = Inches(0.63)

    sectPr = sec2._sectPr
    cols = sectPr.xpath('./w:cols')
    if cols:
        cols[0].set(qn('w:num'), '2')
        cols[0].set(qn('w:space'), '720') # 0.5 inch gap
    else:
        new_cols = OxmlElement('w:cols')
        new_cols.set(qn('w:num'), '2')
        new_cols.set(qn('w:space'), '720')
        sectPr.append(new_cols)

    with open(MD_PATH, "r", encoding="utf-8") as f:
        md_text = f.read()

    lines = md_text.split('\n')
    i = 0
    in_code = False
    code_lines = []

    while i < len(lines):
        line = lines[i]
        sline = line.strip()

        if sline.startswith("# AEGIS AI") or sline.startswith("**S. Meenatchi") or sline.startswith("**Mrs. R. Shalini") or sline.startswith("Department of Artificial") or sline.startswith("Villupuram") or sline.startswith("Email:") or sline.startswith("*Register No") or sline.startswith("Assistant Professor") or sline == "---":
            i += 1
            continue

        if sline.startswith("```"):
            if in_code:
                in_code = False
                p_code = doc.add_paragraph()
                p_code.paragraph_format.space_before = Pt(3)
                p_code.paragraph_format.space_after = Pt(5)
                p_code.paragraph_format.line_spacing = Pt(8.5)
                r_c = p_code.add_run(sanitize_xml("\n".join(code_lines)))
                r_c.font.name = 'Consolas'
                r_c.font.size = Pt(6.5)
                r_c.font.color.rgb = RGBColor(14, 116, 144)
                code_lines = []
            else:
                in_code = True
                code_lines = []
            i += 1
            continue

        if in_code:
            code_lines.append(line)
            i += 1
            continue

        if sline.startswith("### Abstract"):
            i += 1
            while i < len(lines) and lines[i].strip() == "":
                i += 1
            if i < len(lines):
                p_abs = doc.add_paragraph()
                p_abs.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
                p_abs.paragraph_format.space_after = Pt(6)
                p_abs.paragraph_format.line_spacing = Pt(11)
                r_head = p_abs.add_run("Abstract—")
                r_head.bold = True
                r_head.font.size = Pt(9)
                r_body = p_abs.add_run(sanitize_xml(lines[i].strip()))
                r_body.font.size = Pt(9)
                r_body.font.bold = True
            i += 1
            continue

        if sline.startswith("**Index Terms**"):
            ktxt = sline.replace("**Index Terms**—", "")
            p_k = doc.add_paragraph()
            p_k.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
            p_k.paragraph_format.space_after = Pt(10)
            p_k.paragraph_format.line_spacing = Pt(11)
            r_kh = p_k.add_run("Index Terms—")
            r_kh.bold = True
            r_kh.italic = True
            r_kh.font.size = Pt(9)
            r_kb = p_k.add_run(sanitize_xml(ktxt))
            r_kb.font.size = Pt(9)
            r_kb.italic = True
            i += 1
            continue

        if sline.startswith("## "):
            htxt = sline.replace("## ", "").strip()
            p_h1 = doc.add_paragraph()
            p_h1.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p_h1.paragraph_format.space_before = Pt(12)
            p_h1.paragraph_format.space_after = Pt(4)
            p_h1.paragraph_format.keep_with_next = True
            r_h1 = p_h1.add_run(sanitize_xml(htxt.upper()))
            r_h1.bold = True
            r_h1.font.size = Pt(10)
            i += 1
            continue

        if sline.startswith("### "):
            htxt = sline.replace("### ", "").strip()
            p_h2 = doc.add_paragraph()
            p_h2.paragraph_format.space_before = Pt(8)
            p_h2.paragraph_format.space_after = Pt(3)
            p_h2.paragraph_format.keep_with_next = True
            r_h2 = p_h2.add_run(sanitize_xml(htxt))
            r_h2.italic = True
            r_h2.bold = True
            r_h2.font.size = Pt(9.5)
            i += 1
            continue

        if sline.startswith("#### "):
            htxt = sline.replace("#### ", "").strip()
            p_h3 = doc.add_paragraph()
            p_h3.paragraph_format.space_before = Pt(6)
            p_h3.paragraph_format.space_after = Pt(2)
            p_h3.paragraph_format.keep_with_next = True
            r_h3 = p_h3.add_run(sanitize_xml(htxt))
            r_h3.bold = True
            r_h3.font.size = Pt(9)
            i += 1
            continue

        if sline.startswith("- ") or sline.startswith("* "):
            btxt = sline[2:].strip().replace("**", "").replace("$", "")
            p_b = doc.add_paragraph(style='List Bullet')
            p_b.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
            p_b.paragraph_format.space_after = Pt(3)
            p_b.paragraph_format.line_spacing = Pt(11.5)
            r_b = p_b.add_run(sanitize_xml(btxt))
            r_b.font.size = Pt(9.5)
            i += 1
            continue

        if sline.startswith("[") and "]" in sline and sline[1:3].isdigit():
            p_ref = doc.add_paragraph()
            p_ref.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
            p_ref.paragraph_format.space_after = Pt(3)
            p_ref.paragraph_format.line_spacing = Pt(10.5)
            p_ref.paragraph_format.left_indent = Inches(0.2)
            p_ref.paragraph_format.first_line_indent = Inches(-0.2)
            r_ref = p_ref.add_run(sanitize_xml(sline.replace("*", "")))
            r_ref.font.size = Pt(8)
            i += 1
            continue

        if sline != "":
            if sline.startswith("|") and sline.endswith("|"):
                p_t = doc.add_paragraph()
                p_t.paragraph_format.space_after = Pt(2)
                p_t.paragraph_format.line_spacing = Pt(10)
                clean_row = " | ".join([c.strip() for c in sline.split("|")[1:-1]])
                r_t = p_t.add_run(sanitize_xml(clean_row))
                r_t.font.name = 'Consolas'
                r_t.font.size = Pt(7.5)
            else:
                p_text = doc.add_paragraph()
                p_text.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
                p_text.paragraph_format.space_after = Pt(5)
                p_text.paragraph_format.line_spacing = Pt(12)
                p_text.paragraph_format.first_line_indent = Inches(0.15)
                clean_p = sline.replace("**", "").replace("$", "")
                r_txt = p_text.add_run(sanitize_xml(clean_p))
                r_txt.font.size = Pt(9.5)

        i += 1

    doc.save(DOCX_PATH)
    print(f"[SUCCESS] IEEE A4 Two-Column Word Document saved to {DOCX_PATH}!")


# ==============================================================================
# 2. BUILD EXACT IEEE A4 TWO-COLUMN PDF (.PDF)
# ==============================================================================
def create_ieee_a4_pdf():
    print(f"[PDF] Creating IEEE A4 Two-Column PDF at {PDF_PATH}...")

    # Exact IEEE A4 Column Layout
    # A4_WIDTH = 595.32, A4_HEIGHT = 841.92
    left_m = 45.36
    right_m = 45.36
    gutter = 18.0
    col_w = (A4_WIDTH - left_m - right_m - gutter) / 2.0  # 243.3 pt
    top_m = 45.0
    bottom_m = 48.0
    full_h = A4_HEIGHT - top_m - bottom_m  # 748.92 pt

    # Page 1: Header Top Frame (full width for title + authors) + 2 Column Frames below
    top_header_h = 210.0
    p1_col_h = full_h - top_header_h - 10.0

    frame_top = Frame(left_m, A4_HEIGHT - top_m - top_header_h, A4_WIDTH - left_m - right_m, top_header_h, id='top_frame', topPadding=0, bottomPadding=0, leftPadding=0, rightPadding=0)
    frame_p1_col1 = Frame(left_m, bottom_m, col_w, p1_col_h, id='p1_col1', topPadding=6, bottomPadding=0, leftPadding=0, rightPadding=0)
    frame_p1_col2 = Frame(left_m + col_w + gutter, bottom_m, col_w, p1_col_h, id='p1_col2', topPadding=6, bottomPadding=0, leftPadding=0, rightPadding=0)

    # Later Pages: Standard Two Columns from top to bottom
    frame_col1 = Frame(left_m, bottom_m, col_w, full_h, id='col1', topPadding=10, bottomPadding=0, leftPadding=0, rightPadding=0)
    frame_col2 = Frame(left_m + col_w + gutter, bottom_m, col_w, full_h, id='col2', topPadding=10, bottomPadding=0, leftPadding=0, rightPadding=0)

    doc = BaseDocTemplate(PDF_PATH, pagesize=(A4_WIDTH, A4_HEIGHT))
    template_page1 = PageTemplate(id='Page1', frames=[frame_top, frame_p1_col1, frame_p1_col2])
    template_later = PageTemplate(id='LaterPages', frames=[frame_col1, frame_col2])
    doc.addPageTemplates([template_page1, template_later])

    styles = getSampleStyleSheet()

    c_primary = colors.HexColor("#0f172a")
    c_secondary = colors.HexColor("#1e293b")
    c_accent = colors.HexColor("#1d4ed8")
    c_border = colors.HexColor("#94a3b8")
    c_bg_light = colors.HexColor("#f8fafc")

    title_style = ParagraphStyle(
        'A4Title',
        parent=styles['Normal'],
        fontName='Times-Bold',
        fontSize=15,
        leading=18,
        alignment=1, # Center
        textColor=c_primary,
        spaceAfter=8
    )

    authors_style = ParagraphStyle(
        'A4Authors',
        parent=styles['Normal'],
        fontName='Times-Roman',
        fontSize=9,
        leading=12.5,
        alignment=1, # Center
        textColor=c_secondary,
        spaceAfter=10
    )

    abstract_style = ParagraphStyle(
        'A4Abstract',
        parent=styles['Normal'],
        fontName='Times-BoldItalic',
        fontSize=8.5,
        leading=11.5,
        alignment=4, # Justify
        textColor=c_primary,
        spaceAfter=6
    )

    keywords_style = ParagraphStyle(
        'A4Keywords',
        parent=styles['Normal'],
        fontName='Times-Italic',
        fontSize=8.5,
        leading=11.5,
        alignment=4,
        textColor=c_primary,
        spaceAfter=8
    )

    h1_style = ParagraphStyle(
        'A4H1',
        parent=styles['Normal'],
        fontName='Times-Bold',
        fontSize=10,
        leading=12.5,
        alignment=1, # Centered Roman Numerals
        textColor=c_accent,
        spaceBefore=10,
        spaceAfter=4,
        keepWithNext=True
    )

    h2_style = ParagraphStyle(
        'A4H2',
        parent=styles['Normal'],
        fontName='Times-BoldItalic',
        fontSize=9,
        leading=11.5,
        textColor=c_secondary,
        spaceBefore=7,
        spaceAfter=3,
        keepWithNext=True
    )

    body_style = ParagraphStyle(
        'A4Body',
        parent=styles['Normal'],
        fontName='Times-Roman',
        fontSize=10.0,
        leading=14.0,
        alignment=4, # Justify
        firstLineIndent=10,
        textColor=c_primary,
        spaceAfter=5
    )

    bullet_style = ParagraphStyle(
        'A4Bullet',
        parent=styles['Normal'],
        fontName='Times-Roman',
        fontSize=10.0,
        leading=14.0,
        alignment=4,
        leftIndent=12,
        firstLineIndent=-8,
        textColor=c_primary,
        spaceAfter=4
    )

    code_style = ParagraphStyle(
        'A4Code',
        parent=styles['Normal'],
        fontName='Courier',
        fontSize=6.8,
        leading=8.6,
        textColor=colors.HexColor("#0284c7"),
        spaceBefore=3,
        spaceAfter=5
    )

    ref_style = ParagraphStyle(
        'A4Ref',
        parent=styles['Normal'],
        fontName='Times-Roman',
        fontSize=7.5,
        leading=9.5,
        alignment=4,
        leftIndent=12,
        firstLineIndent=-12,
        textColor=c_primary,
        spaceAfter=3
    )

    table_cell_style = ParagraphStyle(
        'A4TCell',
        parent=styles['Normal'],
        fontName='Times-Roman',
        fontSize=6.5,
        leading=8,
        alignment=1,
        textColor=c_primary
    )

    table_cell_left = ParagraphStyle(
        'A4TCellLeft',
        parent=styles['Normal'],
        fontName='Times-Roman',
        fontSize=6.5,
        leading=8,
        alignment=0,
        textColor=c_primary
    )

    story = []

    # 1. Top Header on Page 1 (Title + Authors)
    story.append(Paragraph("AEGIS AI: Multi-Tier Autonomous Framework for Real-Time Blockchain Fraud, Rug Pull, and Smart Contract Anomaly Detection Using Multi-Chain Machine Learning Ensembles and Topological Graph Forensics", title_style))
    story.append(Spacer(1, 2))

    author_block = (
        "<b>S. Meenatchi Sundaram</b> (Reg. 421123106029)<sup>1</sup>, <b>Mrs. R. Shalini</b> (Assistant Professor)<sup>2</sup><br/>"
        "Department of Artificial Intelligence and Data Science, IFET College of Engineering (An Autonomous Institution)<br/>"
        "Villupuram, Tamil Nadu, India | Email: <sup>1</sup> meenatchisundaram3@gmail.com, <sup>2</sup> shalini.aids@ifet.ac.in"
    )
    story.append(Paragraph(author_block, authors_style))
    story.append(HRFlowable(width="100%", thickness=0.8, color=colors.HexColor("#cbd5e1"), spaceAfter=6))

    # Move from Top Header Frame into Column 1 of Page 1
    story.append(FrameBreak())
    story.append(NextPageTemplate('LaterPages'))

    # Parse and flow all content through the two columns
    with open(MD_PATH, "r", encoding="utf-8") as f:
        md_text = f.read()

    lines = md_text.split('\n')
    i = 0
    in_code = False
    code_lines = []
    table_lines = []

    while i < len(lines):
        line = lines[i]
        sline = line.strip()

        if sline.startswith("# AEGIS AI") or sline.startswith("**S. Meenatchi") or sline.startswith("**Mrs. R. Shalini") or sline.startswith("Department of Artificial") or sline.startswith("Villupuram") or sline.startswith("Email:") or sline.startswith("*Register No") or sline.startswith("Assistant Professor") or sline == "---":
            i += 1
            continue

        # Code block
        if sline.startswith("```"):
            if in_code:
                in_code = False
                c_str = "\n".join(code_lines)
                code_p = Preformatted(c_str, code_style)
                code_t = Table([[code_p]], colWidths=[col_w])
                code_t.setStyle(TableStyle([
                    ('BACKGROUND', (0,0), (-1,-1), colors.HexColor("#090d16")),
                    ('BOX', (0,0), (-1,-1), 0.5, colors.HexColor("#334155")),
                    ('TOPPADDING', (0,0), (-1,-1), 4),
                    ('BOTTOMPADDING', (0,0), (-1,-1), 4),
                    ('LEFTPADDING', (0,0), (-1,-1), 4),
                    ('RIGHTPADDING', (0,0), (-1,-1), 4),
                ]))
                story.append(code_t)
                story.append(Spacer(1, 4))
                code_lines = []
            else:
                in_code = True
                code_lines = []
            i += 1
            continue

        if in_code:
            code_lines.append(line)
            i += 1
            continue

        # Tables
        if sline.startswith("|") and sline.endswith("|"):
            table_lines.append(sline)
            i += 1
            if i < len(lines) and lines[i].strip().startswith("|"):
                continue
            else:
                if len(table_lines) >= 2:
                    rows = []
                    header_line = table_lines[0]
                    headers = [c.strip() for c in header_line.split("|")[1:-1]]
                    ncols = len(headers)
                    t_col_w = col_w / ncols

                    h_row = [Paragraph(f"<b>{h}</b>", table_cell_style) for h in headers]
                    rows.append(h_row)

                    for trow in table_lines[2:]:
                        cols = [c.strip() for c in trow.split("|")[1:-1]]
                        if len(cols) == ncols:
                            rcells = []
                            for idx, ctext in enumerate(cols):
                                if idx == 0:
                                    rcells.append(Paragraph(ctext, table_cell_left))
                                else:
                                    rcells.append(Paragraph(ctext, table_cell_style))
                            rows.append(rcells)

                    t = Table(rows, colWidths=[t_col_w]*ncols)
                    t.setStyle(TableStyle([
                        ('BACKGROUND', (0,0), (-1,0), c_accent),
                        ('BOX', (0,0), (-1,-1), 0.5, c_border),
                        ('INNERGRID', (0,0), (-1,-1), 0.3, colors.HexColor("#e2e8f0")),
                        ('TOPPADDING', (0,0), (-1,-1), 2),
                        ('BOTTOMPADDING', (0,0), (-1,-1), 2),
                        ('LEFTPADDING', (0,0), (-1,-1), 2),
                        ('RIGHTPADDING', (0,0), (-1,-1), 2),
                        ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.white, c_bg_light])
                    ]))
                    story.append(Spacer(1, 3))
                    story.append(t)
                    story.append(Spacer(1, 4))
                table_lines = []
                continue

        # Abstract
        if sline.startswith("### Abstract"):
            i += 1
            while i < len(lines) and lines[i].strip() == "":
                i += 1
            if i < len(lines):
                abs_txt = "<b>Abstract—</b>" + lines[i].strip()
                story.append(Paragraph(abs_txt, abstract_style))
            i += 1
            continue

        # Keywords / Index Terms
        if sline.startswith("**Index Terms**"):
            ktxt = "<b><i>Index Terms—</i></b><i>" + sline.replace("**Index Terms**—", "") + "</i>"
            story.append(Paragraph(ktxt, keywords_style))
            story.append(HRFlowable(width="100%", thickness=0.5, color=colors.HexColor("#cbd5e1"), spaceAfter=6))
            i += 1
            continue

        # Level 1 Heading
        if sline.startswith("## "):
            sec_txt = sline.replace("## ", "").strip().upper()
            story.append(Spacer(1, 4))
            story.append(Paragraph(f"<b>{sec_txt}</b>", h1_style))
            story.append(HRFlowable(width="100%", thickness=0.4, color=c_accent, spaceAfter=4))
            i += 1
            continue

        # Level 2 Heading
        if sline.startswith("### "):
            subsec = sline.replace("### ", "").strip()
            story.append(Paragraph(f"<b><i>{subsec}</i></b>", h2_style))
            i += 1
            continue

        # Level 3 Heading
        if sline.startswith("#### "):
            sub3 = sline.replace("#### ", "").strip()
            story.append(Paragraph(f"<b>{sub3}</b>", h2_style))
            i += 1
            continue

        # Bullets
        if sline.startswith("- ") or sline.startswith("* "):
            btxt = sline[2:].strip().replace("**", "").replace("$", "")
            story.append(Paragraph(f"• {btxt}", bullet_style))
            i += 1
            continue

        # Numbered list
        if re.match(r'^\d+\.\s+', sline):
            n_txt = re.sub(r'^\d+\.\s+', '', sline).replace("**", "").replace("$", "")
            prefix = sline.split()[0]
            story.append(Paragraph(f"<b>{prefix}</b> {n_txt}", bullet_style))
            i += 1
            continue

        # References
        if sline.startswith("[") and "]" in sline and sline[1:3].isdigit():
            story.append(Paragraph(sline.replace("*", ""), ref_style))
            i += 1
            continue

        # Regular Text
        if sline != "":
            clean_p = re.sub(r'\*\*(.*?)\*\*', r'<b>\1</b>', sline)
            clean_p = re.sub(r'\*(.*?)\*', r'<i>\1</i>', clean_p)
            clean_p = re.sub(r'\$([^\$]+)\$', r'<i>\1</i>', clean_p)
            story.append(Paragraph(clean_p, body_style))

        i += 1

    doc.build(story, canvasmaker=IEEENumberedCanvas)
    print(f"[SUCCESS] IEEE A4 Two-Column PDF saved to {PDF_PATH}!")

if __name__ == "__main__":
    create_ieee_docx()
    create_ieee_a4_pdf()
