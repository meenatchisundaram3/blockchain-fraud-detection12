import os
import csv
from datetime import datetime
from sqlalchemy.orm import Session
from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.pdfgen import canvas

from app.models.blockchain import TokenAnalysis, WalletAnalysis
from app.models.report import Report

# Directory to save PDF/CSV reports
REPORTS_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../static/reports"))

def get_report_file_paths(report_id: str, ext: str) -> str:
    """Return physical path for saving report files."""
    os.makedirs(REPORTS_DIR, exist_ok=True)
    return os.path.join(REPORTS_DIR, f"report_{report_id}.{ext}")

class NumberedCanvas(canvas.Canvas):
    """Custom canvas that adds page numbers and security watermarks dynamically."""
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
            canvas.Canvas.showPage(self)
        canvas.Canvas.save(self)

    def draw_page_decorations(self, page_count: int):
        self.saveState()
        
        # 1. Background Diagonal Watermark
        self.setFont("Helvetica-Bold", 42)
        self.setFillColor(colors.HexColor('#0f172a'), alpha=0.04)
        self.translate(300, 400)
        self.rotate(45)
        self.drawCentredString(0, 0, "AEGIS AI • VERIFIED DOSSIER")
        self.restoreState()

        # 2. Running Footer Line & Info
        self.saveState()
        self.setStrokeColor(colors.HexColor('#cbd5e1'))
        self.setLineWidth(0.5)
        self.line(40, 45, 572, 45)

        self.setFont("Helvetica-Bold", 8)
        self.setFillColor(colors.HexColor('#64748b'))
        self.drawString(40, 32, "CONFIDENTIAL — AEGIS AI BLOCKCHAIN FORENSICS")
        
        self.setFont("Helvetica", 8)
        page_text = f"Page {self._pageNumber} of {page_count}"
        self.drawRightString(572, 32, page_text)
        self.restoreState()

def build_pdf_report(report: Report, db: Session) -> str:
    """Generate an executive security audit PDF report with dark branding and threat level badges."""
    file_path = get_report_file_paths(str(report.id), "pdf")
    
    # 1. Fetch analysis details
    if report.type == "token":
        analysis = db.query(TokenAnalysis).filter(TokenAnalysis.token.has(address=report.target_address)).order_by(TokenAnalysis.created_at.desc()).first()
        if not analysis:
            raise ValueError("Token analysis details not found.")
        subject_name = f"{analysis.token.name or 'Smart Contract'} ({analysis.token.symbol or 'EVM'})"
        explanation = analysis.ai_explanation
        recommendations = analysis.recommendations
        details = analysis.check_details
        verified_str = "YES (Etherscan Verified)" if analysis.is_contract_verified else "NO (Unverified Source Bytecode)"
    else:
        analysis = db.query(WalletAnalysis).filter(WalletAnalysis.wallet.has(address=report.target_address)).order_by(WalletAnalysis.created_at.desc()).first()
        if not analysis:
            raise ValueError("Wallet analysis details not found.")
        subject_name = f"Wallet Asset ({report.target_address[:8]}...{report.target_address[-6:]})"
        explanation = analysis.ai_recommendation
        recommendations = "Audit wallet transfer origin and counterparties prior to authorizing transactions."
        details = {
            "cyclic_transfers": "Flagged" if analysis.behaviors.get("cyclic_transfers") else "Safe",
            "high_tx_frequency": "Flagged" if analysis.behaviors.get("high_tx_frequency") else "Safe",
            "blacklist_interactions": "Flagged" if analysis.behaviors.get("blacklist_interactions") else "Safe",
            "funding_origin": analysis.behaviors.get("funding_origin", "Unknown")
        }
        verified_str = "N/A (EOA / Cluster Address)"

    # Threat Badge colors
    if report.risk_score >= 70.0:
        badge_text = "CRITICAL HAZARD DETECTED"
        badge_bg = colors.HexColor('#ef4444')
    elif report.risk_score >= 40.0:
        badge_text = "MODERATE SUSPICIOUS PATTERNS"
        badge_bg = colors.HexColor('#f59e0b')
    else:
        badge_text = "HEALTHY AUDIT PROFILE"
        badge_bg = colors.HexColor('#10b981')

    doc = SimpleDocTemplate(
        file_path,
        pagesize=letter,
        rightMargin=40,
        leftMargin=40,
        topMargin=40,
        bottomMargin=55
    )

    styles = getSampleStyleSheet()
    
    # Custom Cyber Styles
    banner_title_style = ParagraphStyle(
        'BannerTitle',
        parent=styles['Heading1'],
        fontName='Helvetica-Bold',
        fontSize=18,
        leading=22,
        textColor=colors.HexColor('#38bdf8'),
        alignment=0
    )

    banner_sub_style = ParagraphStyle(
        'BannerSub',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=8,
        leading=11,
        textColor=colors.HexColor('#94a3b8'),
        alignment=0
    )
    
    section_style = ParagraphStyle(
        'CyberSection',
        parent=styles['Heading2'],
        fontName='Helvetica-Bold',
        fontSize=11,
        leading=15,
        textColor=colors.HexColor('#0f172a'),
        spaceBefore=12,
        spaceAfter=6
    )

    body_style = ParagraphStyle(
        'CyberBody',
        parent=styles['BodyText'],
        fontName='Helvetica',
        fontSize=8.5,
        leading=12.5,
        textColor=colors.HexColor('#334155'),
        spaceAfter=8
    )

    badge_style = ParagraphStyle(
        'BadgeStyle',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=10,
        leading=12,
        textColor=colors.white,
        alignment=1  # Center
    )

    story = []

    # 1. Dark Navy Cover Header Banner
    header_content = [
        [
            Paragraph("<b>AEGIS AI • ON-CHAIN FORENSICS CERTIFICATE</b>", banner_title_style),
        ],
        [
            Paragraph(f"AUDIT ID: {report.id} &nbsp;|&nbsp; GENERATED: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')} UTC", banner_sub_style)
        ]
    ]
    header_table = Table(header_content, colWidths=[532])
    header_table.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), colors.HexColor('#0f172a')),
        ('PADDING', (0,0), (-1,-1), 12),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
        ('BOTTOMPADDING', (0,0), (-1,0), 4),
    ]))
    story.append(header_table)
    story.append(Spacer(1, 8))
    
    # 2. Risk Rating Badge Card
    badge_table = Table([[Paragraph(f"<b>{badge_text} &nbsp;•&nbsp; RISK SCORE: {report.risk_score:.1f} / 100</b>", badge_style)]], colWidths=[532])
    badge_table.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), badge_bg),
        ('PADDING', (0,0), (-1,-1), 7),
        ('ALIGN', (0,0), (-1,-1), 'CENTER'),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
    ]))
    story.append(badge_table)
    story.append(Spacer(1, 10))

    # 3. Overview Target Metadata Table
    overview_data = [
        [Paragraph("<b>Audit Target Subject:</b>", body_style), Paragraph(f"<b>{subject_name}</b>", body_style)],
        [Paragraph("<b>Asset Classification:</b>", body_style), Paragraph(report.type.upper(), body_style)],
        [Paragraph("<b>Target Address / Hash:</b>", body_style), Paragraph(f"<font name='Courier'>{report.target_address}</font>", body_style)],
        [Paragraph("<b>Bytecode Verification:</b>", body_style), Paragraph(verified_str, body_style)],
    ]
    
    overview_table = Table(overview_data, colWidths=[150, 382])
    overview_table.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), colors.HexColor('#f8fafc')),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor('#cbd5e1')),
        ('PADDING', (0,0), (-1,-1), 5),
        ('ALIGN', (0,0), (-1,-1), 'LEFT'),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
    ]))
    story.append(overview_table)

    # 4. AI Forensics Narrative
    story.append(Paragraph("1. Explainable AI Forensics Narrative", section_style))
    story.append(Paragraph(explanation, body_style))

    # 5. Security Recommendations
    story.append(Paragraph("2. Executive Security Recommendations", section_style))
    story.append(Paragraph(recommendations, body_style))

    # 6. Parameter Metrics Audit Matrix
    story.append(Paragraph("3. On-Chain Parameter Audit Matrix", section_style))
    
    metrics_data = [
        [Paragraph("<b>Security Parameter</b>", body_style), Paragraph("<b>Audit Metric Value</b>", body_style)]
    ]
    
    row_idx = 1
    table_styles = [
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor('#e2e8f0')),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor('#cbd5e1')),
        ('PADDING', (0,0), (-1,-1), 4.5),
        ('ALIGN', (0,0), (-1,-1), 'LEFT'),
    ]

    for k, v in details.items():
        if k != "xai_contributions":
            key_label = k.replace("_", " ").title()
            val_label = str(v)
            metrics_data.append([Paragraph(key_label, body_style), Paragraph(val_label, body_style)])
            if row_idx % 2 == 1:
                table_styles.append(('BACKGROUND', (0, row_idx), (-1, row_idx), colors.HexColor('#f8fafc')))
            row_idx += 1
        
    metrics_table = Table(metrics_data, colWidths=[232, 300])
    metrics_table.setStyle(TableStyle(table_styles))
    story.append(metrics_table)
    
    # Build Document using NumberedCanvas
    doc.build(story, canvasmaker=NumberedCanvas)
    return file_path

def build_csv_report(report: Report, db: Session) -> str:
    """Generate a tabular CSV listing all checked metrics."""
    file_path = get_report_file_paths(str(report.id), "csv")
    
    if report.type == "token":
        analysis = db.query(TokenAnalysis).filter(TokenAnalysis.token.has(address=report.target_address)).order_by(TokenAnalysis.created_at.desc()).first()
        details = analysis.check_details if analysis else {}
    else:
        analysis = db.query(WalletAnalysis).filter(WalletAnalysis.wallet.has(address=report.target_address)).order_by(WalletAnalysis.created_at.desc()).first()
        details = analysis.behaviors if analysis else {}

    with open(file_path, mode="w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["Aegis Shield Audit Log", "ID", str(report.id)])
        writer.writerow(["Target Address", report.target_address])
        writer.writerow(["Target Type", report.type])
        writer.writerow(["Risk Score", report.risk_score])
        writer.writerow(["Generated Time", datetime.now().strftime('%Y-%m-%d %H:%M:%S')])
        writer.writerow([])
        
        writer.writerow(["Checked Parameter", "Audit Value"])
        for k, v in details.items():
            key_label = k.replace("_", " ").title()
            writer.writerow([key_label, v])

    return file_path
