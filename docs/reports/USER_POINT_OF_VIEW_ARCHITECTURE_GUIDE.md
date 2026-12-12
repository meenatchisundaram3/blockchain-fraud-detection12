# AEGIS AI — User Point-of-View Architecture Guide
*Tailored for Final Year Project Review Defense (IFET College of Engineering)*

---

## 1. Overview: Matching Your College Review Theme

This **User Point-of-View Architecture** is custom-designed to match the exact visual layout and color palette of your presentation slides:
- **Slide 10**: *Base Paper Methodology* (Chen et al., IEEE TSE 2024)
- **Slide 15**: *Proposed Review-II Modification* (AEGIS AI Phase-II)

It translates the internal machine learning and RPC mechanics into a **clear, end-to-end User Experience Journey** that your supervisor and review panel can understand in seconds.

---

## 2. File Assets Ready for Review

| Asset | File Path | Usage |
|---|---|---|
| **Draw.io File (Fully Editable)** | [`User_Point_of_View_Architecture.drawio`](file:///d:/finalyear%20project/User_Point_of_View_Architecture.drawio) | Open in [app.diagrams.net](https://app.diagrams.net) or Draw.io to show to mam or edit |
| **Draw.io Copy** | [`Architecture_Diagram_User_POV.drawio`](file:///d:/finalyear%20project/Architecture_Diagram_User_POV.drawio) | Secondary copy for Draw.io extension |
| **High-Resolution PNG (300 DPI)** | [`User_Point_of_View_Architecture.png`](file:///d:/finalyear%20project/User_Point_of_View_Architecture.png) | Insert directly into PowerPoint slide deck |
| **Presentation Slide Copy** | [`Architecture_Diagram_User_POV.png`](file:///d:/finalyear%20project/Architecture_Diagram_User_POV.png) | High-res presentation image |

---

## 3. The 5-Block User Point-of-View Flow

```
[ Block 1: Teal ]            [ Block 2: Blue ]             [ Center: 3 Orange Blocks ]             [ Block 4: Navy ]             [ Block 5: Red Dashed ]
User Input & Network ──▶ Interactive User Portal ──┬──▶ Live Threat Scoreboard (0-100) ───┬──▶ Pre-Trade Safety Verdict ──▶  NEW: PHASE-II MODULE
 (0x Address on ETH/BSC)   (React Cyber UI & RPC)   ├──▶ Explainable AI (XAI) Panel       ├──▶  (Clear Buy/Avoid Decision)     (Live Mempool Guard)
                                                    └──▶ Wallet & Contract Heuristics    ──┘  (Download PDF Dossier)           (Zero-Day Tx Listener)
                                                                                                                               (Pending Rug Warning)
══════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════
Bottom Box (Green Dashed): User Journey: Input Address ➔ Instant AI Audit ➔ Plain-English Reasons ➔ Safe Trade Decision + Phase-II Mempool Alert
```

### Block 1: User Input & Network Selection (Teal `#0f766e`)
- **What the user does**: The trader or auditor simply copies and pastes a smart contract address (e.g., `0x7a25...`) and chooses the blockchain network (**Ethereum, BNB Smart Chain, Polygon, Arbitrum, Base**).
- **User takeaway**: No coding or terminal needed; simple one-field input.

### Block 2: Interactive User Dashboard Portal (Blue `#1e3a8a`)
- **What happens**: The React 18 frontend establishes connection with backend RPC nodes to fetch verified bytecode, reserves, and transaction history in under 150 milliseconds.
- **User takeaway**: Instant loading with real-time feedback indicator.

### Block 3: The 3 Core Intelligence Cards (Orange `#d97706`)
These 3 parallel cards give the user immediate visual clarity without technical jargon:
1. **Live Threat Scoreboard**: Displays a color-coded gauge from **0 to 100** (*Safe: 0–30, Suspicious: 31–70, Critical Trap: 71–100*).
2. **Explainable AI (XAI) Panel**: Explains **WHY** the token is dangerous in plain English (*e.g., "99% Sell Tax detected", "Creator owns 84% supply", "Trading can be paused by owner"*).
3. **Wallet & Contract Heuristics**: Shows liquidity lock duration, developer wallet history, and honeypot simulation checks.

### Block 4: Pre-Trade Safety Verdict & PDF Dossier (Navy `#0f172a`)
- **What the user gains**:
  - A definitive **Verdict**: **SAFE TO TRADE** vs. **CRITICAL RISK — DO NOT BUY**.
  - A **One-Click Downloadable PDF Audit Dossier** with timestamp and cryptographic signature for personal records or compliance.

### Block 5: NEW: Phase-II Live Mempool Guard (Red Dashed `#fff1f2` / `#e11d48`)
- **The Review-II Innovation**:
  - Standard tools only scan static code. If the creator pulls liquidity later, the user loses money.
  - AEGIS AI Phase-II connects to a **WebSocket Mempool Listener** that detects the creator's *pending* `removeLiquidity()` transaction in the pending transaction pool.
  - **The user receives an instant push alert BEFORE the scam transaction confirms on-chain**, giving them time to exit.

---

## 4. How to Explain This to Mam (Simple English Script)

When your supervisor asks: *"Explain the User Point of View Architecture to me"*, say these exact lines:

> *"Respected Mam, this diagram represents AEGIS AI entirely from our end-user's perspective — how a regular crypto investor or security auditor interacts with our system.*
>
> *1. **First (Block 1 - Teal)**: The user pastes any smart contract address and selects the blockchain, such as Ethereum or BSC.*
>
> *2. **Second (Block 2 - Blue)**: Our React dashboard connects to multi-chain RPC nodes and runs a sub-150 millisecond security scan.*
>
> *3. **Third (The 3 Center Blocks - Orange)**: We display three simple, transparent cards:*
>    - *A **Threat Scoreboard** from 0 to 100,*
>    - *An **Explainable AI Panel** that gives plain English reasons instead of confusing code,*
>    - *And **Contract Heuristics** checking liquidity locks and whale holdings.*
>
> *4. **Fourth (Block 4 - Navy)**: The user receives a clear **Pre-Trade Verdict** — Buy or Avoid — and can download a complete PDF audit report with one click.*
>
> *5. **Finally (Block 5 - Red Dotted)**: This is our **Review-II Proposed Extension**. If a malicious developer tries to drain liquidity later, our Mempool WebSocket intercepts the pending transaction and alerts the user **before** the block is mined, preventing financial loss in real time.*
>
> *This flow proves how AEGIS AI bridges complex AI and bytecode analysis into a simple, life-saving decision tool for everyday users."*
