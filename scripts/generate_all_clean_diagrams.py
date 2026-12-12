import os
import matplotlib.pyplot as plt
import matplotlib.patches as patches

def generate_siva_style_flow_diagram():
    """Generate System Flow Diagram matching Siva's Slide 5 monochromatic/clean layered architecture style."""
    fig, ax = plt.subplots(figsize=(13.33, 7.5), dpi=300)
    fig.patch.set_facecolor('#ffffff')
    ax.set_facecolor('#ffffff')
    ax.set_xlim(0, 13.33)
    ax.set_ylim(0, 7.5)
    ax.axis('off')

    # Diagram Title
    ax.text(6.66, 7.15, "AEGIS AI - System Flow Diagram", ha='center', va='center',
            fontsize=18, fontweight='bold', fontfamily='DejaVu Sans', color='#0f172a')

    # Helper for crisp boxed layers
    def draw_box(x, y, w, h, title="", bg='#ffffff', edge='#0f172a', lw=1.5, ls='-'):
        rect = patches.Rectangle((x, y), w, h, facecolor=bg, edgecolor=edge, linewidth=lw, linestyle=ls)
        ax.add_patch(rect)
        if title:
            ax.text(x + w/2, y + h - 0.22, title, ha='center', va='center',
                    fontsize=10.5, fontweight='bold', fontfamily='DejaVu Sans', color='#0f172a')

    def draw_subbox(x, y, w, h, title, subtext="", bg='#f8fafc', edge='#334155', lw=1.0):
        rect = patches.Rectangle((x, y), w, h, facecolor=bg, edgecolor=edge, linewidth=lw)
        ax.add_patch(rect)
        if subtext:
            ax.text(x + w/2, y + h/2 + 0.12, title, ha='center', va='center',
                    fontsize=8.5, fontweight='bold', fontfamily='DejaVu Sans', color='#0f172a')
            ax.text(x + w/2, y + h/2 - 0.14, subtext, ha='center', va='center',
                    fontsize=7.2, fontfamily='DejaVu Sans', color='#475569')
        else:
            ax.text(x + w/2, y + h/2, title, ha='center', va='center',
                    fontsize=8.5, fontweight='bold', fontfamily='DejaVu Sans', color='#0f172a')

    # MAIN COLUMN (0.6 to 10.2)
    # Layer 0: UI Layer (y=5.75, h=1.25 -> top=7.0, bottom=5.75)
    draw_box(0.6, 5.75, 9.6, 1.25, "USER INTERFACE LAYER (React 18 + Web3 Cyber Dashboard)")
    ui_items = [
        ("Token Input", "Paste 0x Addr"),
        ("Live Dashboard", "Multi-Chain View"),
        ("Threat Score", "0–100 Gauge"),
        ("XAI Panel", "SHAP Feature View"),
        ("Honeypot Test", "Simulated Swap"),
        ("PDF Export", "Audit Dossier"),
        ("Mempool Bell", "Push Alerts")
    ]
    sub_w = 1.25
    gap = 0.10
    start_x = 0.8
    for i, (t, s) in enumerate(ui_items):
        draw_subbox(start_x + i * (sub_w + gap), 5.88, sub_w, 0.78, t, s)

    # Layer 1: Ingestion & Telemetry (y=4.25, h=1.1 -> top=5.35, bottom=4.25)
    draw_box(0.6, 4.25, 9.6, 1.1, "LAYER 1: MULTI-CHAIN DATA INGESTION & RPC PIPELINE")
    draw_subbox(0.8, 4.38, 2.8, 0.65, "Multi-Chain RPC Nodes", "(Ethereum, BSC, Polygon, Arb, Base)")
    draw_subbox(3.9, 4.38, 2.9, 0.65, "Bytecode Fetcher", "eth_getCode + Etherscan API")
    draw_subbox(7.1, 4.38, 2.9, 0.65, "DEX Pool Ingestion", "Uniswap / PancakeSwap Pair Reserves")

    # Layer 2 & 3 Combined Pipeline (y=2.15, h=1.75 -> top=3.90, bottom=2.15)
    draw_box(0.6, 2.15, 9.6, 1.75, "ANALYTICS & AI DETECTION PIPELINE", bg='#f8fafc', ls='--')
    
    # Layer 2: Feature Engineering
    draw_box(0.8, 2.28, 4.5, 1.25, "LAYER 2: 13-FEATURE EXTRACTION")
    draw_subbox(0.95, 2.75, 4.2, 0.35, "Liquidity & Whale Metrics (Lock %, Dev Holdings %)")
    draw_subbox(0.95, 2.38, 4.2, 0.35, "Honeypot Rules (Sell Tax %, Mint/Blacklist Traps)")

    # Layer 3: AI Inference & XAI
    draw_box(5.5, 2.28, 4.5, 1.25, "LAYER 3: ML INFERENCE & EXPLAINABLE AI")
    draw_subbox(5.65, 2.75, 4.2, 0.35, "Random Forest Classifier (96.45% F1-Score)")
    draw_subbox(5.65, 2.38, 4.2, 0.35, "TreeSHAP Explainable AI (Plain-English Attribution)")

    # Layer 4: Decision & Defense (y=0.50, h=1.3 -> top=1.80, bottom=0.50)
    draw_box(0.6, 0.50, 9.6, 1.3, "LAYER 4: DECISION VERDICT & REAL-TIME DEFENSE ENGINE")
    draw_subbox(0.8, 0.65, 2.8, 0.82, "Pre-Trade Verdict", "Safe / Suspicious / Malicious\n(0-100 Score)")
    draw_subbox(3.9, 0.65, 2.9, 0.82, "PDF Security Dossier", "Automated Cryptographic\nAudit Report")
    draw_subbox(7.1, 0.65, 2.9, 0.82, "Review-II: Mempool Guard", "WebSocket JSON-RPC Listener\n(Pre-Block Scam Interception)", bg='#fff1f2', edge='#e11d48')

    # EVALUATION LAYER (10.5 to 12.7)
    draw_box(10.5, 2.15, 2.2, 4.85)
    ax.text(11.6, 6.70, "EVALUATION\nLAYER", ha='center', va='center',
            fontsize=10.0, fontweight='bold', fontfamily='DejaVu Sans', color='#0f172a')
    ax.text(11.6, 6.22, "(Offline & Online\nValidation)", ha='center', va='center',
            fontsize=8.0, fontfamily='DejaVu Sans', color='#475569')

    eval_text = (
        "Dataset Benchmark:\n"
        "• 12,480 Smart Contracts\n"
        "• Verified Rug Pulls\n\n"
        "Model Metrics:\n"
        "• Accuracy: 96.45%\n"
        "• Precision: 96.80%\n"
        "• Recall: 96.10%\n"
        "• F1-Score: 0.9645\n\n"
        "Speed Benchmark:\n"
        "• Latency: <150 ms\n"
        "• Multi-Chain RPC"
    )
    ax.text(11.6, 4.15, eval_text, ha='center', va='center',
            fontsize=8.2, fontfamily='DejaVu Sans', color='#1e293b', linespacing=1.25)

    # Legend
    leg = patches.Rectangle((10.5, 0.50), 2.2, 1.3, facecolor='#ffffff', edgecolor='#0f172a', linewidth=1.0)
    ax.add_patch(leg)
    ax.text(11.6, 1.58, "System Legend", ha='center', va='center', fontsize=9.0, fontweight='bold', fontfamily='DejaVu Sans')
    
    # Legend items
    r1 = patches.Rectangle((10.7, 1.20), 0.25, 0.18, facecolor='#ffffff', edgecolor='#0f172a', linewidth=1.0)
    ax.add_patch(r1)
    ax.text(11.05, 1.29, "Phase-I Core Flow", va='center', fontsize=7.5, fontfamily='DejaVu Sans')

    r2 = patches.Rectangle((10.7, 0.90), 0.25, 0.18, facecolor='#fff1f2', edgecolor='#e11d48', linewidth=1.0)
    ax.add_patch(r2)
    ax.text(11.05, 0.99, "Phase-II Extension", va='center', fontsize=7.5, fontfamily='DejaVu Sans', color='#be123c', fontweight='bold')

    r3 = patches.Rectangle((10.7, 0.60), 0.25, 0.18, facecolor='#f8fafc', edgecolor='#0f172a', linewidth=1.0, linestyle='--')
    ax.add_patch(r3)
    ax.text(11.05, 0.69, "Composite Pipeline", va='center', fontsize=7.5, fontfamily='DejaVu Sans')

    # Main Downward Connecting Arrows (Cleanly placed in gaps between boxes)
    arrow_main = dict(arrowstyle="-|>,head_length=0.32,head_width=0.20", color="#0f172a", lw=2.0)
    ax.annotate("", xy=(5.4, 5.37), xytext=(5.4, 5.73), arrowprops=arrow_main)
    ax.annotate("", xy=(5.4, 3.92), xytext=(5.4, 4.23), arrowprops=arrow_main)
    ax.annotate("", xy=(5.4, 1.82), xytext=(5.4, 2.13), arrowprops=arrow_main)

    # Horizontal subbox arrows
    arrow_sub = dict(arrowstyle="->,head_length=0.25,head_width=0.15", color="#334155", lw=1.2)
    ax.annotate("", xy=(3.88, 4.62), xytext=(3.62, 4.62), arrowprops=arrow_sub)
    ax.annotate("", xy=(7.08, 4.62), xytext=(6.82, 4.62), arrowprops=arrow_sub)
    ax.annotate("", xy=(3.88, 1.14), xytext=(3.62, 1.14), arrowprops=arrow_sub)
    ax.annotate("", xy=(7.08, 1.14), xytext=(6.82, 1.14), arrowprops=arrow_sub)

    # Dashed connection to Evaluation Layer
    arrow_eval = dict(arrowstyle="-", color="#64748b", lw=1.2, linestyle='--')
    ax.plot([10.2, 10.5], [6.2, 6.2], color="#64748b", lw=1.2, linestyle='--')
    ax.plot([10.2, 10.5], [4.67, 4.67], color="#64748b", lw=1.2, linestyle='--')
    ax.plot([10.2, 10.5], [3.0, 3.0], color="#64748b", lw=1.2, linestyle='--')
    ax.plot([10.2, 10.5], [1.22, 1.22], color="#64748b", lw=1.2, linestyle='--')

    plt.tight_layout()
    out_path = r"d:\finalyear project\System_Flow_Diagram_Siva_Style.png"
    plt.savefig(out_path, dpi=300, facecolor=fig.get_facecolor(), bbox_inches='tight', pad_inches=0.1)
    plt.close()
    print("Generated:", out_path)

def generate_base_paper_algorithm_flowchart():
    """Generate 7-step vertical flowchart for Base Paper Algorithm matching Siva's Slide 12."""
    fig, ax = plt.subplots(figsize=(13.33, 7.5), dpi=300)
    fig.patch.set_facecolor('#ffffff')
    ax.set_facecolor('#ffffff')
    ax.set_xlim(0, 13.33)
    ax.set_ylim(0, 7.5)
    ax.axis('off')

    steps = [
        ("Step 1: Input Smart Contract Bytecode", "Acquire verified EVM bytecode and Solidity source from Etherscan API (12,480 contracts)"),
        ("Step 2: Opcode Disassembly & Instruction Parsing", "Parse raw binary bytecode into sequential opcodes (PUSH, JUMP, SLOAD, SSTORE) and isolate runtime code"),
        ("Step 3: Basic Block Partitioning (JUMP / JUMPI Targets)", "Partition opcode sequence into basic code blocks demarcated by JUMP and JUMPI jump targets"),
        ("Step 4: Control Flow Graph (CFG) Construction", "Construct directed Control Flow Graph (CFG) representing inter-block execution branching"),
        ("Step 5: Symbolic State-Variable Write Analysis (SSTORE)", "Traverse CFG paths to inspect state-variable write permissions (SSTORE) and caller privilege checks"),
        ("Step 6: Privileged Modifier & Owner Permission Check", "Inspect onlyOwner modifier overrides, unconstrained transfer functions, and owner-only mint privileges"),
        ("Step 7: Exploit Pattern Matching & Binary Risk Classification", "Match graph against 3 exploit patterns (fee traps, owner withdrawals, fake burns) -> Malicious vs. Benign")
    ]

    box_w = 9.2
    box_h = 0.72
    start_y = 6.6
    gap_y = 0.22
    box_x = (13.33 - box_w) / 2

    arrow_style = dict(arrowstyle="-|>,head_length=0.3,head_width=0.18", color="#0f172a", lw=1.5)

    for i, (title, sub) in enumerate(steps):
        curr_y = start_y - i * (box_h + gap_y)
        
        # Fancy rounded box
        rect = patches.FancyBboxPatch((box_x, curr_y), box_w, box_h,
                                      boxstyle="round,pad=0.08,rounding_size=0.08",
                                      facecolor='#f8fafc', edgecolor='#0f172a', linewidth=1.2)
        ax.add_patch(rect)
        
        ax.text(box_x + box_w/2, curr_y + box_h - 0.23, title, ha='center', va='center',
                fontsize=9.8, fontweight='bold', fontfamily='DejaVu Sans', color='#0f172a')
        ax.text(box_x + box_w/2, curr_y + 0.22, sub, ha='center', va='center',
                fontsize=8.0, fontfamily='DejaVu Sans', color='#334155')

        # Arrow to next box
        if i < len(steps) - 1:
            next_y = curr_y - gap_y
            ax.annotate("", xy=(box_x + box_w/2, curr_y - gap_y + 0.02),
                        xytext=(box_x + box_w/2, curr_y),
                        arrowprops=arrow_style)

    plt.tight_layout()
    out_path = r"d:\finalyear project\Base_Paper_Algorithm_Flowchart.png"
    plt.savefig(out_path, dpi=300, facecolor=fig.get_facecolor(), bbox_inches='tight', pad_inches=0.1)
    plt.close()
    print("Generated:", out_path)

def generate_review2_modified_block_diagram():
    """Generate clean Review-II architecture diagram matching Siva's Slide 16 with NO overlapping text."""
    fig, ax = plt.subplots(figsize=(13.33, 7.5), dpi=300)
    fig.patch.set_facecolor('#ffffff')
    ax.set_facecolor('#ffffff')
    ax.set_xlim(0, 13.33)
    ax.set_ylim(0, 7.5)
    ax.axis('off')

    def draw_rounded(x, y, w, h, bg, edge, t1, t2=None, is_dotted=False, text_color='#ffffff', title_size=9.2, sub_size=7.6):
        ls = '--' if is_dotted else '-'
        lw = 1.6 if is_dotted else 1.2
        rect = patches.FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.08,rounding_size=0.1",
                                      facecolor=bg, edgecolor=edge, linewidth=lw, linestyle=ls)
        ax.add_patch(rect)
        if t2:
            ax.text(x + w/2, y + h/2 + 0.16, t1, ha='center', va='center',
                    fontsize=title_size, fontweight='bold', fontfamily='DejaVu Sans', color=text_color)
            ax.text(x + w/2, y + h/2 - 0.16, t2, ha='center', va='center',
                    fontsize=sub_size, fontfamily='DejaVu Sans', color=text_color)
        else:
            ax.text(x + w/2, y + h/2, t1, ha='center', va='center',
                    fontsize=title_size, fontweight='bold', fontfamily='DejaVu Sans', color=text_color)

    # TOP ROW: Added Review-II Extensions (Red Dotted Boxes)
    draw_rounded(0.8, 5.3, 2.5, 1.2, '#fff1f2', '#e11d48', "Mempool Zero-Day Listener", "WebSocket JSON-RPC (Added)", is_dotted=True, text_color='#be123c')
    draw_rounded(3.7, 5.3, 2.7, 1.2, '#fff1f2', '#e11d48', "Bytecode Decompiler", "Automated CFG Extraction (Added)", is_dotted=True, text_color='#be123c')
    draw_rounded(6.8, 5.3, 2.7, 1.2, '#fff1f2', '#e11d48', "Cross-Chain DEX Reserves", "Multi-Chain Depth Tracking (Added)", is_dotted=True, text_color='#be123c')
    draw_rounded(9.9, 5.3, 2.6, 1.2, '#fff1f2', '#e11d48', "Zero-Day Swap Sandbox", "Simulated Buy/Sell Traps (Added)", is_dotted=True, text_color='#be123c')

    # MIDDLE ROW: Core Baseline Pipeline (Solid Colored Boxes)
    draw_rounded(0.8, 3.3, 2.5, 1.3, '#0f766e', '#115e59', "On-Chain Token Data", "& Bytecode (RPC)", text_color='#ffffff')
    draw_rounded(3.7, 3.3, 2.7, 1.3, '#1e3a8a', '#172554', "13-Feature Extraction", "& Normalization", text_color='#ffffff')
    draw_rounded(6.8, 3.3, 2.7, 1.3, '#d97706', '#b45309', "Random Forest Classifier", "+ TreeSHAP XAI Engine", text_color='#ffffff')
    draw_rounded(9.9, 3.3, 2.6, 1.3, '#0f172a', '#020617', "Auditor Dashboard", "0–100 Score & PDF Export", text_color='#ffffff')

    # BOTTOM LARGE CONTAINER: Infrastructure & Defense Pipeline (Added in Review-II)
    container = patches.FancyBboxPatch((0.8, 0.6), 11.7, 2.0, boxstyle="round,pad=0.08,rounding_size=0.1",
                                       facecolor='#ffffff', edgecolor='#e11d48', linewidth=1.5, linestyle='--')
    ax.add_patch(container)
    ax.text(6.65, 2.32, "Security, Infrastructure & Real-Time Defense Pipeline (Added in Review-II)",
            ha='center', va='center', fontsize=10.0, fontweight='bold', fontfamily='DejaVu Sans', color='#be123c')

    infra_items = [
        ("Multi-Chain RPC", "5 EVM Blockchains\n(Tier 1 Telemetry)"),
        ("WebSocket Mempool Guard", "Pending Tx Interception\n(Tier 2 Real-Time)"),
        ("Isolated EVM Sandbox", "Honeypot Simulation\n(Tier 3 Zero-Day)"),
        ("Browser Push Alerts", "Instant User Warning\n(Tier 4 Notification)"),
        ("PDF Dossier Generator", "Cryptographic Audit\n(Tier 5 Reporting)")
    ]
    inf_w = 2.15
    inf_gap = 0.18
    inf_start_x = 1.05
    for i, (t1, t2) in enumerate(infra_items):
        draw_rounded(inf_start_x + i * (inf_w + inf_gap), 0.8, inf_w, 1.3,
                     '#fff1f2', '#fca5a5', t1, t2, is_dotted=False, text_color='#991b1b', title_size=8.8, sub_size=7.4)

    # Connecting Arrows
    arrow_horiz = dict(arrowstyle="-|>,head_length=0.3,head_width=0.18", color="#1e293b", lw=1.8)
    ax.annotate("", xy=(3.65, 3.95), xytext=(3.35, 3.95), arrowprops=arrow_horiz)
    ax.annotate("", xy=(6.75, 3.95), xytext=(6.45, 3.95), arrowprops=arrow_horiz)
    ax.annotate("", xy=(9.85, 3.95), xytext=(9.55, 3.95), arrowprops=arrow_horiz)

    # Top-to-middle dotted red arrows
    arrow_red_down = dict(arrowstyle="-|>,head_length=0.25,head_width=0.15", color="#e11d48", lw=1.5, linestyle='--')
    ax.annotate("", xy=(2.05, 4.65), xytext=(2.05, 5.25), arrowprops=arrow_red_down)
    ax.annotate("", xy=(5.05, 4.65), xytext=(5.05, 5.25), arrowprops=arrow_red_down)
    ax.annotate("", xy=(8.15, 4.65), xytext=(8.15, 5.25), arrowprops=arrow_red_down)
    ax.annotate("", xy=(11.2, 4.65), xytext=(11.2, 5.25), arrowprops=arrow_red_down)

    plt.tight_layout()
    out_path = r"d:\finalyear project\Review2_Modified_Block_Diagram_Clean.png"
    plt.savefig(out_path, dpi=300, facecolor=fig.get_facecolor(), bbox_inches='tight', pad_inches=0.1)
    plt.close()
    print("Generated:", out_path)

if __name__ == "__main__":
    generate_siva_style_flow_diagram()
    generate_base_paper_algorithm_flowchart()
    generate_review2_modified_block_diagram()
