import os
from reportlab.lib import colors
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak, KeepTogether, HRFlowable
)
from reportlab.pdfgen import canvas

class NumberedCanvas(canvas.Canvas):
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
            self.draw_page_number(num_pages)
            canvas.Canvas.showPage(self)
        canvas.Canvas.save(self)

    def draw_page_number(self, page_count):
        self.saveState()
        self.setFont("Helvetica", 9)
        self.setFillColor(colors.HexColor("#64748B"))
        
        # Header (pages after page 1)
        if self._pageNumber > 1:
            self.drawString(54, 11 * inch - 36, "AEGIS AI: Review 2 Defense & Viva Preparation Guide")
            self.setStrokeColor(colors.HexColor("#CBD5E1"))
            self.setLineWidth(0.5)
            self.line(54, 11 * inch - 42, 8.5 * inch - 54, 11 * inch - 42)
            
        # Footer
        text = f"Page {self._pageNumber} of {page_count}"
        self.drawRightString(8.5 * inch - 54, 32, text)
        self.drawString(54, 32, "S. Meenatchi Sundaram (421123106029) | Dept. of AI & DS")
        self.setStrokeColor(colors.HexColor("#CBD5E1"))
        self.setLineWidth(0.5)
        self.line(54, 46, 8.5 * inch - 54, 46)
        self.restoreState()

def build_pdf(filename="docs/reports/AEGIS_AI_Review_2_Viva_Guide.pdf"):
    os.makedirs(os.path.dirname(filename), exist_ok=True)
    doc = SimpleDocTemplate(
        filename,
        pagesize=letter,
        leftMargin=54,
        rightMargin=54,
        topMargin=54,
        bottomMargin=54
    )

    styles = getSampleStyleSheet()

    # Custom Palette
    NAVY = colors.HexColor("#0D253F")
    DARK_BLUE = colors.HexColor("#1E3A8A")
    SLATE = colors.HexColor("#334155")
    MUTED = colors.HexColor("#64748B")
    LIGHT_BG = colors.HexColor("#F8FAFC")
    BORDER = colors.HexColor("#E2E8F0")
    GREEN = colors.HexColor("#0F766E")
    RED_ACCENT = colors.HexColor("#B91C1C")

    # Typography styles
    title_style = ParagraphStyle(
        'DocTitle',
        parent=styles['Heading1'],
        fontName='Helvetica-Bold',
        fontSize=20,
        leading=24,
        textColor=NAVY,
        spaceAfter=6,
        alignment=0
    )
    subtitle_style = ParagraphStyle(
        'DocSubtitle',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=11,
        leading=15,
        textColor=DARK_BLUE,
        spaceAfter=14
    )
    h1_style = ParagraphStyle(
        'SectionH1',
        parent=styles['Heading1'],
        fontName='Helvetica-Bold',
        fontSize=14,
        leading=18,
        textColor=NAVY,
        spaceBefore=14,
        spaceAfter=8,
        keepWithNext=True
    )
    h2_style = ParagraphStyle(
        'SlideTitle',
        parent=styles['Heading2'],
        fontName='Helvetica-Bold',
        fontSize=11,
        leading=14,
        textColor=DARK_BLUE,
        spaceBefore=8,
        spaceAfter=4,
        keepWithNext=True
    )
    body_style = ParagraphStyle(
        'Body',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=9.5,
        leading=13.5,
        textColor=SLATE,
        spaceAfter=5
    )
    body_bold = ParagraphStyle(
        'BodyBold',
        parent=body_style,
        fontName='Helvetica-Bold',
        textColor=NAVY
    )
    speech_style = ParagraphStyle(
        'SpeechBox',
        parent=styles['Normal'],
        fontName='Helvetica-Oblique',
        fontSize=9.5,
        leading=14,
        textColor=colors.HexColor("#0F172A")
    )
    q_style = ParagraphStyle(
        'QuestionStyle',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=10.5,
        leading=14,
        textColor=RED_ACCENT,
        spaceBefore=6,
        spaceAfter=2,
        keepWithNext=True
    )
    ans_style = ParagraphStyle(
        'AnswerStyle',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=9.5,
        leading=13.5,
        textColor=SLATE,
        spaceAfter=6
    )

    story = []

    # Title & Metadata Banner
    story.append(Paragraph("AEGIS AI — Review 2 Viva & Presentation Master Guide", title_style))
    story.append(Paragraph("PROJECT TITLE: AEGIS AI: AI-BASED BLOCKCHAIN FRAUD AND RUG PULL DETECTION PLATFORM", subtitle_style))
    
    meta_data = [
        [
            Paragraph("<b>Candidate:</b> S. Meenatchi Sundaram<br/><b>Reg. No:</b> 421123106029<br/><b>Degree:</b> B.Tech (Final Year AI & DS)", body_style),
            Paragraph("<b>Supervisor:</b> Mrs. R. Shalini, (AP / AI&DS)<br/><b>Department:</b> Artificial Intelligence & Data Science<br/><b>Subject Code:</b> 23AD8701 — Project Work", body_style)
        ]
    ]
    meta_table = Table(meta_data, colWidths=[240, 264])
    meta_table.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), LIGHT_BG),
        ('BOX', (0,0), (-1,-1), 1, BORDER),
        ('INNERGRID', (0,0), (-1,-1), 0.5, BORDER),
        ('TOPPADDING', (0,0), (-1,-1), 6),
        ('BOTTOMPADDING', (0,0), (-1,-1), 6),
        ('LEFTPADDING', (0,0), (-1,-1), 8),
        ('RIGHTPADDING', (0,0), (-1,-1), 8),
    ]))
    story.append(meta_table)
    story.append(Spacer(1, 10))

    # SECTION 1: 60-Second Opening Speech
    story.append(Paragraph("1. The 60-Second Opening Speech (How to Start Confidently)", h1_style))
    opening_text = """
    <b>"Good morning respected evaluators, panel members, and my supervisor Mrs. R. Shalini mam.<br/>
    I am S. Meenatchi Sundaram, Final Year Artificial Intelligence and Data Science. Today, I am presenting Review 2 of my project: 'AEGIS AI: AI-BASED BLOCKCHAIN FRAUD AND RUG PULL DETECTION PLATFORM'.<br/><br/>
    In Review 1, the respected panel asked critical questions regarding model diversity, real-time scalability for millions of users, and how to detect fake tokens on day one. In Review 2, I have fully implemented these solutions: developing a 4-model soft-voting ensemble achieving 97.21% accuracy, a Zero-Day Token Authenticity Engine, and a Real-Time Mempool Radar load-tested to over 1,200 requests per second. Let me present the implementation details."</b>
    """
    op_table = Table([[Paragraph(opening_text, speech_style)]], colWidths=[504])
    op_table.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), colors.HexColor("#EFF6FF")),
        ('BOX', (0,0), (-1,-1), 1, colors.HexColor("#93C5FD")),
        ('LEFTPADDING', (0,0), (-1,-1), 10),
        ('RIGHTPADDING', (0,0), (-1,-1), 10),
        ('TOPPADDING', (0,0), (-1,-1), 8),
        ('BOTTOMPADDING', (0,0), (-1,-1), 8),
    ]))
    story.append(op_table)
    story.append(Spacer(1, 10))

    # SECTION 2: Slide-by-Slide Script
    story.append(Paragraph("2. Slide-by-Slide Presentation Script (What to Speak)", h1_style))
    story.append(Paragraph("Spend 30 to 45 seconds per slide. Focus on the bold spoken text.", body_style))

    slides = [
        ("Slide 1: Title Slide",
         "Department of AI & DS, Subject Code 23AD8701, Supervisor Mrs. R. Shalini (AP/AI&DS).",
         '"This is my project title: AEGIS AI. It is supervised by Mrs. R. Shalini, Assistant Professor, Department of Artificial Intelligence and Data Science. Subject Code: 23AD8701."'),
        
        ("Slide 2: Outline",
         "11-point structured review agenda.",
         '"Today’s presentation covers 11 key milestones: actions taken from Review 1, problem statement, 10 base papers surveyed, proposed system architecture, algorithm, simulation results with comparative benchmarks, PO/PSO mapping, and completion status."'),
         
        ("Slide 3: Recap & Review 1 Feedback",
         "Recap of Review 1 concept and the 4 panel suggestions.",
         '"In Review 1, we introduced smart contract auditing using ML. The panel suggested four things: train multiple diverse models, explain real-time scalability for millions of users, detect zero-day fake vs original tokens, and add continuous monitoring of pending transactions."'),

        ("Slide 4: Review 1 Comments and Actions Taken (CRITICAL SLIDE)",
         "5x3 Table mapping all 4 panel comments to 100% completed actions.",
         '"Here is our 100% completed action matrix: For multiple models, I built an ensemble combining Random Forest, XGBoost, Gradient Boosting, and MLP, reaching 97.21% accuracy. For scalability, I built an asynchronous FastAPI backend with Redis caching, tested with Locust to 1,200 req/sec. For zero-day tokens, I created the Token Authenticity Engine using Levenshtein distance. For continuous monitoring, I implemented the live Mempool Threat Radar."'),

        ("Slide 5: Problem Statement and Objectives",
         "$2B+ annual losses, zero-day blindspots, single model errors.",
         '"Over $2 Billion is lost annually to cryptocurrency rug pulls and scams. Existing tools fail because they need 24-72 hours of trading history, leaving day-one buyers unprotected, and single models have high false alarms. Our objective is a multi-model consensus system with sub-second threat scoring."'),

        ("Slide 6: Literature Survey (10 Base Papers)",
         "Gao et al. 2023, Mazorra et al. 2023, Xia et al. 2024, plus 7 papers.",
         '"We surveyed 10 peer-reviewed papers: Gao et al. analyzed bytecode with 91.8% accuracy but had 14.2% false alarms; Mazorra et al. used tree models on DEX trades but failed on new tokens; Xia et al. used holder concentration but could be tricked by wallet splitting. The other 7 papers confirm that single models degrade over time and show the need for live mempool monitoring."'),

        ("Slide 7: Research Gap",
         "Single model fragility, zero-day cold-start, disconnected modalities, lack of production systems.",
         '"We identified 4 clear gaps: Single-model fragility, the zero-day cold-start blindspot, disconnected analysis looking at code alone or transactions alone, and the lack of production-grade caching APIs for real users."'),

        ("Slide 8: Proposed Method (Block Diagram)",
         "4-tier architecture: Ingestion, Feature Engineering, Consensus, Interface.",
         '"This is our proposed architecture. Tier 1 ingests data from RPC nodes and mempool; Tier 2 extracts 24 features from bytecode and on-chain metrics; Tier 3 runs the 4-model AI voting engine; Tier 4 serves results via FastAPI and Redis to our React dashboard."'),

        ("Slide 9: Design of Proposed Work",
         "4 core modules: Data Collection, Feature Pipeline, Multi-Model Voting, Web Dashboard.",
         '"Our system consists of 4 modules: Module 1 collects blockchain data with Redis sub-millisecond caching; Module 2 extracts 24 features including hidden mint flags and holder concentration; Module 3 runs parallel inference across 4 models; Module 4 provides a modern React dashboard with live risk badges."'),

        ("Slide 10: Flow Diagram and Algorithm",
         "8-step fraud detection workflow and soft-voting formula.",
         '"When an address or mempool transaction arrives: 1) Redis cache is checked in <5ms; 2) Zero-Day check calculates name similarity to catch clone tokens; 3) Bytecode is disassembled for trapdoors; 4) 24 features are extracted; 5) Predictions run across all 4 models; 6) Soft-voting combines the scores (P = 0.30*RF + 0.30*XGB + 0.25*GB + 0.15*MLP); 7) If risk > 50%, an alert is triggered."'),

        ("Slide 11: Simulation Software and Parameters",
         "Tools used and exact model hyperparameters (5-Fold Stratified CV, 20,000+ contracts).",
         '"Our stack uses Python 3.11, Scikit-Learn, XGBoost, FastAPI, Redis, React, and Locust. We trained on over 20,000 smart contracts using 5-Fold Stratified Cross-Validation to prevent data leakage, tuning 100 trees for Random Forest and a 0.08 learning rate for XGBoost."'),

        ("Slide 12: Results and Discussion (HIGHLIGHT SLIDE)",
         "Comparative benchmark: Ensemble achieves 97.21% accuracy, 0.988 AUC-ROC, 23% false positive reduction.",
         '"Here is our performance benchmark: Random Forest achieved 95.82%, XGBoost 96.45%, Gradient Boosting 95.20%, and MLP 93.90%. Our AEGIS Voting Ensemble outperformed all individual models, reaching 97.21% accuracy, 97.20% F1-score, and 0.988 AUC-ROC. It reduced false alarms by 23% and runs in under 18ms on cached contracts."'),

        ("Slide 13, 14, 15: PO & PSO Mapping (AI & DS)",
         "Direct mapping to Department of AI & DS competencies (PO1-PO12, PSO1-PSO3).",
         '"Our project maps directly into the AI & DS curriculum: PO1 to PO5 mapped High for applying machine learning, problem analysis, solution design, cross-validation investigations, and modern tool usage. PO7 to PO12 emphasize CPU-efficient inference (saving power) and engineering ethics. PSOs 1, 2, and 3 map High for end-to-end AI pipelines and Web3 applications."'),

        ("Slide 16: Sustainable Development Goals (SDGs)",
         "SDG 9 (AI Infrastructure), SDG 8 (Investor Protection), SDG 16 (Anti-Fraud), SDG 12 (Energy-Efficient ML).",
         '"Our project aligns with 4 UN goals: SDG 9 for resilient digital financial infrastructure; SDG 8 for protecting investor capital from fraud; SDG 16 for mitigating illicit transactions and money laundering; and SDG 12 for using lightweight CPU inference to reduce cloud carbon footprint."'),

        ("Slide 17: Project Outcomes",
         "Scopus conference paper, working software platform, 1,200 req/s backend, open-source dataset.",
         '"Our outcomes include: 1) A Scopus conference paper titled \'AI-Based Multi-Model Consensus for Blockchain Fraud and Rug Pull Detection\', currently under supervisor review; 2) A functional full-stack web application; 3) A benchmarked 1,200 req/sec backend; and 4) An open-source dataset of 20,000 contracts."'),

        ("Slide 18: Conclusion & Status",
         "80% Project Completion; list of completed work and pending final milestones.",
         '"We have completed 80% of our project. All 6 core modules—including ensemble training, zero-day detection, Redis caching, and live mempool streaming—are completed and tested. For the final review, we will connect multi-chain Layer-2 RPC nodes and complete viva documentation."'),

        ("Slide 19: References",
         "Chicago-format academic citations for all base papers.",
         '"These are our academic citations formatted in Chicago style. Thank you. I am now open to questions from the panel."')
    ]

    for title, note, speech in slides:
        slide_content = [
            Paragraph(f"<b>{title}</b>", h2_style),
            Paragraph(f"<b>Key Concept:</b> {note}", body_style),
            Paragraph(f"<b>What to Speak:</b> <i>{speech}</i>", speech_style)
        ]
        t = Table([[slide_content]], colWidths=[504])
        t.setStyle(TableStyle([
            ('BACKGROUND', (0,0), (-1,-1), LIGHT_BG),
            ('BOX', (0,0), (-1,-1), 0.5, BORDER),
            ('LEFTPADDING', (0,0), (-1,-1), 8),
            ('RIGHTPADDING', (0,0), (-1,-1), 8),
            ('TOPPADDING', (0,0), (-1,-1), 5),
            ('BOTTOMPADDING', (0,0), (-1,-1), 5),
        ]))
        story.append(t)
        story.append(Spacer(1, 6))

    # SECTION 3: The 4 Big Review 1 Defense Questions
    story.append(PageBreak())
    story.append(Paragraph("3. The 4 Big Review 1 Defense Questions (Panel Traps & Answers)", h1_style))
    story.append(Paragraph("Reviewers will specifically test your answers to the Review 1 comments. Memorize these answers:", body_style))

    qas = [
        ("Question 1: Why did you use multiple models instead of just using XGBoost or Random Forest?",
         """<b>Your Answer:</b> "Sir/Mam, in fraud detection, a single model has algorithmic bias. Random Forest is great for reducing variance, but can miss edge cases. XGBoost is strong on hard samples, but can overfit on noisy blockchain data. MLP captures complex non-linear combinations. When we combine them into a <b>Soft-Voting Ensemble</b>, one model compensates for the blind spots of another. This directly reduced our false alarms by <b>23%</b> and raised overall accuracy to <b>97.21%</b>." """),

        ("Question 2: How did you deploy for millions of users? Blockchain is slow. How is your system real-time?",
         """<b>Your Answer:</b> "Sir/Mam, our system does not wait for slow blockchain confirmations. We implemented a 3-layer architecture:<br/>
         1) <b>Asynchronous FastAPI Workers:</b> Non-blocking network I/O so thousands of requests are handled concurrently.<br/>
         2) <b>Redis Sub-millisecond Caching:</b> When a token is already scanned, we serve the cached score in under <b>5 milliseconds</b>, preventing repeated RPC calls.<br/>
         3) <b>Locust Stress Testing:</b> We benchmarked the backend under concurrent load, successfully sustaining over <b>1,200 requests per second</b> with zero errors." """),

        ("Question 3: What if a scam token was launched 5 minutes ago with no trading history (Zero-Day)? How does your AI detect it?",
         """<b>Your Answer:</b> "Sir/Mam, this was the exact limitation of existing research. We solved it using our <b>Zero-Day Token Authenticity Engine</b>:<br/>
         1) <b>Lexical Collision / Name Similarity:</b> Scammers clone popular names (e.g., fake 'USDT' or 'PEPE'). We calculate <b>Levenshtein distance</b> against verified registries. If similarity is high but the address is unverified, it is instantly flagged.<br/>
         2) <b>Static Opcode Disassembly:</b> Even with zero trading volume, the bytecode is already on the blockchain. We disassemble the bytecode to check for hidden mint functions, disabled sell transfer logic, and unrenounced owner trapdoors before trading begins." """),

        ("Question 4: What dataset did you use, and how did you prevent data leakage?",
         """<b>Your Answer:</b> "We collected a dataset of over <b>20,000 verified smart contracts</b> across Ethereum and Binance Smart Chain, containing labeled benign contracts, rug pulls, phishing scams, and honeypots.<br/>
         To prevent data leakage and handle class imbalance, we applied <b>5-Fold Stratified Cross-Validation</b>. Every fold maintains the exact proportion of benign vs fraudulent contracts, ensuring our 97.21% accuracy is genuine and generalizable." """)
    ]

    for q, a in qas:
        qa_data = [
            [Paragraph(f"<b>{q}</b>", q_style)],
            [Paragraph(a, ans_style)]
        ]
        t = Table(qa_data, colWidths=[504])
        t.setStyle(TableStyle([
            ('BACKGROUND', (0,0), (-1,-1), colors.HexColor("#FFFBEB")),
            ('BOX', (0,0), (-1,-1), 1, colors.HexColor("#FCD34D")),
            ('LEFTPADDING', (0,0), (-1,-1), 10),
            ('RIGHTPADDING', (0,0), (-1,-1), 10),
            ('TOPPADDING', (0,0), (-1,-1), 6),
            ('BOTTOMPADDING', (0,0), (-1,-1), 6),
        ]))
        story.append(t)
        story.append(Spacer(1, 8))

    # SECTION 4: Live Demo Walkthrough
    story.append(Spacer(1, 6))
    story.append(Paragraph("4. 30-Second Live Demonstration Script (If Panel Asks)", h1_style))
    demo_text = """
    <b>If the panel asks to see the project running, follow this exact 3-step sequence:</b><br/>
    <b>Step 1 (Frontend):</b> Open the browser dashboard. Show the <i>Token Authenticity Banner</i>: <i>'Here, when a user inputs an address, our system instantly flags whether it is an authentic token or a zero-day clone.'</i><br/>
    <b>Step 2 (Mempool):</b> Navigate to the <i>Live Mempool Radar</i>: <i>'This is our live WebSocket stream. It captures unconfirmed pending transactions and scores threat levels in under 500 milliseconds before block finality.'</i><br/>
    <b>Step 3 (API Docs):</b> Switch to <code>http://localhost:8000/docs</code>: <i>'All endpoints are asynchronous microservices documented with OpenAPI, utilizing Redis caching for sub-millisecond retrieval.'</i>
    """
    demo_table = Table([[Paragraph(demo_text, body_style)]], colWidths=[504])
    demo_table.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), colors.HexColor("#F0FDF4")),
        ('BOX', (0,0), (-1,-1), 1, colors.HexColor("#86EFAC")),
        ('LEFTPADDING', (0,0), (-1,-1), 10),
        ('RIGHTPADDING', (0,0), (-1,-1), 10),
        ('TOPPADDING', (0,0), (-1,-1), 6),
        ('BOTTOMPADDING', (0,0), (-1,-1), 6),
    ]))
    story.append(demo_table)
    story.append(Spacer(1, 10))

    # SECTION 5: Golden Rules
    story.append(Paragraph("5. Golden Rules for High Scores Tomorrow", h1_style))
    rules_text = """
    • <b>Remember the Core Numbers:</b> <b>97.21% accuracy</b>, <b>1,200 req/sec throughput</b>, and <b>20,000+ smart contracts dataset</b>.<br/>
    • <b>Do Not Read Off the Slide:</b> Glance at the slide title, look directly at the evaluators, and speak naturally.<br/>
    • <b>Show Gratitude to Panel:</b> When answering Review 1 questions, start with: <i>'As rightly pointed out by the panel in Review 1, we implemented...'</i><br/>
    • <b>Handling Unfamiliar Questions:</b> Say: <i>'That is an excellent research suggestion, sir/mam. We are actively investigating that for our Phase 3 final implementation.'</i>
    """
    rules_table = Table([[Paragraph(rules_text, body_style)]], colWidths=[504])
    rules_table.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), LIGHT_BG),
        ('BOX', (0,0), (-1,-1), 1, BORDER),
        ('LEFTPADDING', (0,0), (-1,-1), 10),
        ('RIGHTPADDING', (0,0), (-1,-1), 10),
        ('TOPPADDING', (0,0), (-1,-1), 6),
        ('BOTTOMPADDING', (0,0), (-1,-1), 6),
    ]))
    story.append(rules_table)

    print(f"Building PDF: {filename}...")
    doc.build(story, canvasmaker=NumberedCanvas)
    print("PDF build successful!")

if __name__ == "__main__":
    build_pdf("docs/reports/AEGIS_AI_Review_2_Viva_Guide.pdf")
    # Also save a copy right in project root for instant access
    import shutil
    shutil.copyfile("docs/reports/AEGIS_AI_Review_2_Viva_Guide.pdf", "Review_2_Viva_Preparation_Guide.pdf")
    print("Saved copy to Review_2_Viva_Preparation_Guide.pdf in root directory.")
