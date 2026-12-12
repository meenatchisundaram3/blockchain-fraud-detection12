# -*- coding: utf-8 -*-
"""
AEGIS AI - IEEE Conference Research Paper PDF Builder
Compiles the comprehensive 7,541-word academic manuscript into a publication-ready
12+ page PDF formatted according to IEEE standards.
"""

import os
import sys
import re

from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, Preformatted, PageBreak, KeepTogether, HRFlowable
)
from reportlab.pdfgen import canvas

PDF_PATH = os.path.join(os.path.dirname(__file__), "AEGIS_AI_IEEE_Research_Paper.pdf")
MD_PATH = os.path.join(os.path.dirname(__file__), "AEGIS_AI_IEEE_Research_Paper.md")

class NumberedCanvas(canvas.Canvas):
    """Two-pass canvas to dynamically compute and print total page count."""
    def __init__(self, *args, **kwargs):
        super(NumberedCanvas, self).__init__(*args, **kwargs)
        self._saved_page_states = []

    def showPage(self):
        self._saved_page_states.append(dict(self.__dict__))
        self._startPage()

    def save(self):
        num_pages = len(self._saved_page_states)
        for state in self._saved_page_states:
            self.__dict__.update(state)
            self.draw_page_decorations(num_pages)
            super(NumberedCanvas, self).showPage()
        super(NumberedCanvas, self).save()

    def draw_page_decorations(self, page_count):
        self.saveState()
        self.setFont("Times-Roman", 8)
        self.setFillColor(colors.HexColor("#475569"))

        # Running Header (pages > 1)
        if self._pageNumber > 1:
            header_text = "IEEE TRANSACTIONS ON INFORMATION FORENSICS AND SECURITY — RESEARCH MANUSCRIPT"
            self.drawString(45, 755, header_text)
            self.setStrokeColor(colors.HexColor("#cbd5e1"))
            self.setLineWidth(0.5)
            self.line(45, 750, 567, 750)

        # Running Footer (all pages)
        self.setStrokeColor(colors.HexColor("#cbd5e1"))
        self.setLineWidth(0.5)
        self.line(45, 42, 567, 42)

        footer_left = "AEGIS AI: Autonomous Multi-Tier Framework for Blockchain Fraud and Rug Pull Detection"
        footer_right = f"Page {self._pageNumber} of {page_count}"
        self.drawString(45, 30, footer_left)
        self.drawRightString(567, 30, footer_right)

        author_tag = "S. Meenatchi Sundaram (Reg. 421123106029) | IFET College of Engineering"
        self.drawCentredString(306, 18, author_tag)
        self.restoreState()


def build_pdf():
    print(f"Reading markdown paper from {MD_PATH}...")
    with open(MD_PATH, "r", encoding="utf-8") as f:
        md_text = f.read()

    doc = SimpleDocTemplate(
        PDF_PATH,
        pagesize=letter,
        leftMargin=45,
        rightMargin=45,
        topMargin=54,
        bottomMargin=54
    )

    styles = getSampleStyleSheet()

    # Custom Typography Palette
    c_primary = colors.HexColor("#0f172a")     # Slate 900
    c_secondary = colors.HexColor("#1e293b")   # Slate 800
    c_accent = colors.HexColor("#1d4ed8")      # Blue 700
    c_border = colors.HexColor("#94a3b8")      # Slate 400
    c_bg_light = colors.HexColor("#f8fafc")    # Slate 50
    c_code_bg = colors.HexColor("#090d16")     # Deep Cyber Dark

    title_style = ParagraphStyle(
        'PaperTitle',
        parent=styles['Normal'],
        fontName='Times-Bold',
        fontSize=18,
        leading=22,
        alignment=1, # Center
        textColor=c_primary,
        spaceAfter=12
    )

    author_style = ParagraphStyle(
        'PaperAuthor',
        parent=styles['Normal'],
        fontName='Times-Roman',
        fontSize=10,
        leading=14,
        alignment=1, # Center
        textColor=c_secondary,
        spaceAfter=14
    )

    abstract_heading = ParagraphStyle(
        'AbstractHeading',
        parent=styles['Normal'],
        fontName='Times-BoldItalic',
        fontSize=10,
        leading=13,
        alignment=0,
        textColor=c_primary,
        spaceBefore=6,
        spaceAfter=4
    )

    abstract_body = ParagraphStyle(
        'AbstractBody',
        parent=styles['Normal'],
        fontName='Times-Italic',
        fontSize=9,
        leading=12.5,
        alignment=4, # Justify
        textColor=colors.HexColor("#1e293b"),
        leftIndent=15,
        rightIndent=15,
        spaceAfter=8
    )

    keywords_style = ParagraphStyle(
        'Keywords',
        parent=styles['Normal'],
        fontName='Times-Bold',
        fontSize=9,
        leading=12,
        alignment=4,
        textColor=c_primary,
        leftIndent=15,
        rightIndent=15,
        spaceAfter=14
    )

    h1_style = ParagraphStyle(
        'SectionH1',
        parent=styles['Normal'],
        fontName='Times-Bold',
        fontSize=12,
        leading=15,
        textColor=c_accent,
        spaceBefore=14,
        spaceAfter=6,
        keepWithNext=True
    )

    h2_style = ParagraphStyle(
        'SectionH2',
        parent=styles['Normal'],
        fontName='Times-BoldItalic',
        fontSize=10.5,
        leading=13.5,
        textColor=c_secondary,
        spaceBefore=10,
        spaceAfter=4,
        keepWithNext=True
    )

    body_style = ParagraphStyle(
        'PaperBody',
        parent=styles['Normal'],
        fontName='Times-Roman',
        fontSize=9.5,
        leading=13.2,
        alignment=4, # Justify
        textColor=c_primary,
        spaceAfter=6
    )

    bullet_style = ParagraphStyle(
        'PaperBullet',
        parent=styles['Normal'],
        fontName='Times-Roman',
        fontSize=9.5,
        leading=13.2,
        alignment=4,
        leftIndent=18,
        firstLineIndent=-10,
        textColor=c_primary,
        spaceAfter=4
    )

    code_style = ParagraphStyle(
        'CodeBox',
        parent=styles['Normal'],
        fontName='Courier',
        fontSize=7.2,
        leading=9.2,
        textColor=colors.HexColor("#38bdf8"),
        spaceBefore=4,
        spaceAfter=6
    )

    table_header_style = ParagraphStyle(
        'TableHeader',
        parent=styles['Normal'],
        fontName='Times-Bold',
        fontSize=8,
        leading=10,
        alignment=1,
        textColor=colors.white
    )

    table_cell_style = ParagraphStyle(
        'TableCell',
        parent=styles['Normal'],
        fontName='Times-Roman',
        fontSize=7.5,
        leading=9.5,
        alignment=1,
        textColor=c_primary
    )

    table_cell_left = ParagraphStyle(
        'TableCellLeft',
        parent=styles['Normal'],
        fontName='Times-Roman',
        fontSize=7.5,
        leading=9.5,
        alignment=0,
        textColor=c_primary
    )

    story = []

    # 1. Title Block
    title_text = "AEGIS AI: Multi-Tier Autonomous Framework for Real-Time Blockchain Fraud, Rug Pull, and Smart Contract Anomaly Detection Using Multi-Chain Machine Learning Ensembles and Topological Graph Forensics"
    story.append(Paragraph(title_text, title_style))
    story.append(Spacer(1, 4))

    # Authors Block
    authors_text = (
        "<b>S. Meenatchi Sundaram</b> (Reg. No: 421123106029)<sup>1</sup>, "
        "<b>Mrs. R. Shalini</b> (Assistant Professor)<sup>2</sup><br/>"
        "<sup>1,2</sup> Department of Artificial Intelligence and Data Science, "
        "IFET College of Engineering (An Autonomous Institution), Villupuram, Tamil Nadu, India<br/>"
        "Email: <sup>1</sup> meenatchisundaram3@gmail.com, <sup>2</sup> shalini.aids@ifet.ac.in"
    )
    story.append(Paragraph(authors_text, author_style))
    story.append(HRFlowable(width="100%", thickness=1, color=colors.HexColor("#cbd5e1"), spaceAfter=10))

    # Parse sections from Markdown text
    lines = md_text.split('\n')
    i = 0
    in_code_block = False
    code_buffer = []
    in_table = False
    table_buffer = []

    while i < len(lines):
        line = lines[i]

        # Code blocks (ASCII diagrams, architectures)
        if line.strip().startswith("```"):
            if in_code_block:
                # Flush code block
                block_str = "\n".join(code_buffer)
                code_p = Preformatted(block_str, code_style)
                code_table = Table([[code_p]], colWidths=[522])
                code_table.setStyle(TableStyle([
                    ('BACKGROUND', (0,0), (-1,-1), c_code_bg),
                    ('BOX', (0,0), (-1,-1), 1, colors.HexColor("#1e293b")),
                    ('TOPPADDING', (0,0), (-1,-1), 6),
                    ('BOTTOMPADDING', (0,0), (-1,-1), 6),
                    ('LEFTPADDING', (0,0), (-1,-1), 10),
                    ('RIGHTPADDING', (0,0), (-1,-1), 10),
                ]))
                story.append(code_table)
                story.append(Spacer(1, 6))
                code_buffer = []
                in_code_block = False
            else:
                in_code_block = True
                code_buffer = []
            i += 1
            continue

        if in_code_block:
            code_buffer.append(line)
            i += 1
            continue

        # Tables (e.g. Table I, Table II, Table III)
        if line.strip().startswith("|") and line.strip().endswith("|"):
            table_buffer.append(line)
            i += 1
            # Check if next line is also a table line
            if i < len(lines) and lines[i].strip().startswith("|"):
                continue
            else:
                # Flush table
                if len(table_buffer) >= 2:
                    rows = []
                    header_line = table_buffer[0]
                    headers = [c.strip() for c in header_line.split("|")[1:-1]]
                    
                    # Compute widths
                    num_cols = len(headers)
                    col_width = 522.0 / num_cols

                    header_row = [Paragraph(f"<b>{h}</b>", table_header_style) for h in headers]
                    rows.append(header_row)

                    for trow in table_buffer[2:]: # Skip separator line
                        cols = [c.strip() for c in trow.split("|")[1:-1]]
                        if len(cols) == num_cols:
                            row_cells = []
                            for idx, ctext in enumerate(cols):
                                # First column left aligned, others centered
                                if idx == 0:
                                    row_cells.append(Paragraph(ctext, table_cell_left))
                                else:
                                    row_cells.append(Paragraph(ctext, table_cell_style))
                            rows.append(row_cells)

                    t = Table(rows, colWidths=[col_width]*num_cols)
                    t.setStyle(TableStyle([
                        ('BACKGROUND', (0,0), (-1,0), c_accent),
                        ('BOX', (0,0), (-1,-1), 0.75, c_border),
                        ('INNERGRID', (0,0), (-1,-1), 0.5, colors.HexColor("#e2e8f0")),
                        ('TOPPADDING', (0,0), (-1,-1), 4),
                        ('BOTTOMPADDING', (0,0), (-1,-1), 4),
                        ('LEFTPADDING', (0,0), (-1,-1), 4),
                        ('RIGHTPADDING', (0,0), (-1,-1), 4),
                        ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.white, c_bg_light])
                    ]))
                    story.append(Spacer(1, 4))
                    story.append(t)
                    story.append(Spacer(1, 6))
                table_buffer = []
                continue

        clean_line = line.strip()

        # Skip main title & authors already rendered
        if clean_line.startswith("# AEGIS AI") or clean_line.startswith("**S. Meenatchi") or clean_line.startswith("**Mrs. R. Shalini") or clean_line.startswith("Department of Artificial") or clean_line.startswith("Villupuram") or clean_line.startswith("Email:") or clean_line.startswith("*Register No"):
            i += 1
            continue

        if clean_line == "---":
            story.append(HRFlowable(width="100%", thickness=0.5, color=colors.HexColor("#e2e8f0"), spaceAfter=8, spaceBefore=8))
            i += 1
            continue

        # Abstract Header
        if clean_line.startswith("### Abstract"):
            story.append(Paragraph("<b>Abstract</b>", abstract_heading))
            i += 1
            continue

        # Keywords Header
        if clean_line.startswith("**Index Terms**"):
            ktxt = clean_line.replace("**Index Terms**—", "<b>Index Terms—</b>")
            story.append(Paragraph(ktxt, keywords_style))
            story.append(HRFlowable(width="100%", thickness=0.8, color=colors.HexColor("#cbd5e1"), spaceAfter=10))
            i += 1
            continue

        # Section Level 1 (e.g. ## I. INTRODUCTION)
        if clean_line.startswith("## "):
            sec_title = clean_line.replace("## ", "").strip()
            story.append(Spacer(1, 6))
            story.append(Paragraph(f"<b>{sec_title}</b>", h1_style))
            story.append(HRFlowable(width="100%", thickness=0.5, color=c_accent, spaceAfter=6))
            i += 1
            continue

        # Section Level 2 (e.g. ### A. Background)
        if clean_line.startswith("### "):
            subsec_title = clean_line.replace("### ", "").strip()
            story.append(Paragraph(f"<i>{subsec_title}</i>", h2_style))
            i += 1
            continue

        # Section Level 3 (e.g. #### Category 1)
        if clean_line.startswith("#### "):
            sub3_title = clean_line.replace("#### ", "").strip()
            story.append(Paragraph(f"<b>{sub3_title}</b>", h2_style))
            i += 1
            continue

        # Bullet Points
        if clean_line.startswith("- ") or clean_line.startswith("* "):
            bullet_txt = clean_line[2:].strip()
            # Handle markdown bold
            bullet_txt = re.sub(r'\*\*(.*?)\*\*', r'<b>\1</b>', bullet_txt)
            bullet_txt = re.sub(r'\*(.*?)\*', r'<i>\1</i>', bullet_txt)
            story.append(Paragraph(f"• {bullet_txt}", bullet_style))
            i += 1
            continue

        # Numbered Lists (1., 2., etc)
        if re.match(r'^\d+\.\s+', clean_line):
            num_txt = re.sub(r'^\d+\.\s+', '', clean_line)
            num_txt = re.sub(r'\*\*(.*?)\*\*', r'<b>\1</b>', num_txt)
            num_txt = re.sub(r'\*(.*?)\*', r'<i>\1</i>', num_txt)
            num_prefix = clean_line.split()[0]
            story.append(Paragraph(f"<b>{num_prefix}</b> {num_txt}", bullet_style))
            i += 1
            continue

        # References block items [1], [2]
        if re.match(r'^\[\d+\]', clean_line):
            ref_txt = re.sub(r'\*(.*?)\*', r'<i>\1</i>', clean_line)
            story.append(Paragraph(ref_txt, table_cell_left))
            story.append(Spacer(1, 3))
            i += 1
            continue

        # Standard Paragraph Text
        if clean_line != "":
            p_txt = re.sub(r'\*\*(.*?)\*\*', r'<b>\1</b>', clean_line)
            p_txt = re.sub(r'\*(.*?)\*', r'<i>\1</i>', p_txt)
            # Math dollar expressions to italic
            p_txt = re.sub(r'\$([^\$]+)\$', r'<i>\1</i>', p_txt)
            
            # Check if this is the abstract text block
            if i < 40 and "Decentralized Finance (DeFi) ecosystems" in p_txt:
                story.append(Paragraph(p_txt, abstract_body))
            else:
                story.append(Paragraph(p_txt, body_style))

        i += 1

    print(f"Compiling document into {PDF_PATH} using NumberedCanvas...")
    doc.build(story, canvasmaker=NumberedCanvas)
    print("[SUCCESS] PDF compiled successfully!")

if __name__ == "__main__":
    build_pdf()
