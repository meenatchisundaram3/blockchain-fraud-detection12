import os
import csv
from datetime import datetime
from sqlalchemy.orm import Session
from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle

from app.models.blockchain import TokenAnalysis, WalletAnalysis
from app.models.report import Report

# Directory to save PDF/CSV reports
REPORTS_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../static/reports"))

def get_report_file_paths(report_id: str, ext: str) -> str:
    """Return physical path for saving report files."""
    os.makedirs(REPORTS_DIR, exist_ok=True)
    return os.path.join(REPORTS_DIR, f"report_{report_id}.{ext}")

def build_pdf_report(report: Report, db: Session) -> str:
    """Generate a clean security audit PDF report for tokens or wallets."""
    file_path = get_report_file_paths(str(report.id), "pdf")
    
    # 1. Fetch analysis details
    if report.type == "token":
        analysis = db.query(TokenAnalysis).filter(TokenAnalysis.token.has(address=report.target_address)).order_by(TokenAnalysis.created_at.desc()).first()
        if not analysis:
            raise ValueError("Token analysis details not found.")
        subject_name = f"{analysis.token.name} ({analysis.token.symbol})"
        explanation = analysis.ai_explanation
        recommendations = analysis.recommendations
        details = analysis.check_details
        verified_str = "YES" if analysis.is_contract_verified else "NO"
    else:
        analysis = db.query(WalletAnalysis).filter(WalletAnalysis.wallet.has(address=report.target_address)).order_by(WalletAnalysis.created_at.desc()).first()
        if not analysis:
            raise ValueError("Wallet analysis details not found.")
        subject_name = f"Wallet Audited ({report.target_address[:6]}...{report.target_address[-4:]})"
        explanation = analysis.ai_recommendation
        recommendations = "Audit wallet origin patterns before interacting."
        details = {
            "cyclic_transfers": "Flagged" if analysis.behaviors.get("cyclic_transfers") else "Safe",
            "high_tx_frequency": "Flagged" if analysis.behaviors.get("high_tx_frequency") else "Safe",
            "blacklist_interactions": "Flagged" if analysis.behaviors.get("blacklist_interactions") else "Safe",
            "funding_origin": analysis.behaviors.get("funding_origin", "Unknown")
        }
        verified_str = "N/A"

    doc = SimpleDocTemplate(
        file_path,
        pagesize=letter,
        rightMargin=40,
        leftMargin=40,
        topMargin=40,
        bottomMargin=40
    )

    styles = getSampleStyleSheet()
    
    # Custom styles
    title_style = ParagraphStyle(
        'TitleStyle',
        parent=styles['Heading1'],
        fontName='Helvetica-Bold',
        fontSize=24,
        leading=28,
        textColor=colors.HexColor('#000000'),
        spaceAfter=15
    )
    
    subtitle_style = ParagraphStyle(
        'SubtitleStyle',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=10,
        textColor=colors.HexColor('#64748b'),
        spaceAfter=30
    )
    
    section_style = ParagraphStyle(
        'SectionStyle',
        parent=styles['Heading2'],
        fontName='Helvetica-Bold',
        fontSize=14,
        leading=18,
        textColor=colors.HexColor('#1e293b'),
        spaceBefore=15,
        spaceAfter=10
    )

    body_style = ParagraphStyle(
        'BodyStyle',
        parent=styles['BodyText'],
        fontName='Helvetica',
        fontSize=10,
        leading=14,
        textColor=colors.HexColor('#334155'),
        spaceAfter=15
    )

    story = []

    # Title
    story.append(Paragraph("AEGIS SHIELD AUDIT REPORT", title_style))
    story.append(Paragraph(f"Generated on: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')} UTC | Target ID: {report.id}", subtitle_style))
    
    # Target overview Table
    overview_data = [
        [Paragraph("<b>Audit Target:</b>", body_style), Paragraph(subject_name, body_style)],
        [Paragraph("<b>Target Type:</b>", body_style), Paragraph(report.type.upper(), body_style)],
        [Paragraph("<b>Contract/Address:</b>", body_style), Paragraph(report.target_address, body_style)],
        [Paragraph("<b>Safety Score:</b>", body_style), Paragraph(f"<b>{report.risk_score} / 100</b>", body_style)],
    ]
    
    overview_table = Table(overview_data, colWidths=[150, 350])
    overview_table.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), colors.HexColor('#f8fafc')),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor('#e2e8f0')),
        ('PADDING', (0,0), (-1,-1), 8),
        ('ALIGN', (0,0), (-1,-1), 'LEFT'),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
    ]))
    
    story.append(overview_table)
    story.append(Spacer(1, 20))

    # AI Audit section
    story.append(Paragraph("AI Forensics Breakdown", section_style))
    story.append(Paragraph(explanation, body_style))

    # Recommendations
    story.append(Paragraph("Aegis Security Recommendations", section_style))
    story.append(Paragraph(recommendations, body_style))

    # Metrics Table
    story.append(Paragraph("Parameter Scan Log", section_style))
    
    metrics_data = [
        [Paragraph("<b>Parameter Checked</b>", body_style), Paragraph("<b>Audit Metric</b>", body_style)]
    ]
    for k, v in details.items():
        key_label = k.replace("_", " ").title()
        val_label = str(v)
        metrics_data.append([Paragraph(key_label, body_style), Paragraph(val_label, body_style)])
        
    metrics_table = Table(metrics_data, colWidths=[250, 250])
    metrics_table.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor('#f1f5f9')),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor('#cbd5e1')),
        ('PADDING', (0,0), (-1,-1), 6),
        ('ALIGN', (0,0), (-1,-1), 'LEFT'),
    ]))
    
    story.append(metrics_table)
    
    # Build Document
    doc.build(story)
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
        # Header
        writer.writerow(["Aegis Shield Audit Log", "ID", str(report.id)])
        writer.writerow(["Target Address", report.target_address])
        writer.writerow(["Target Type", report.type])
        writer.writerow(["Risk Score", report.risk_score])
        writer.writerow(["Generated Time", datetime.now().strftime('%Y-%m-%d %H:%M:%S')])
        writer.writerow([])
        
        # Checked Parameters
        writer.writerow(["Checked Parameter", "Audit Value"])
        for k, v in details.items():
            key_label = k.replace("_", " ").title()
            writer.writerow([key_label, v])

    return file_path
