# AEGIS AI — Review-I Presentation Guide & Script
*Formulated in the Exact 20-Slide Structure of `siva_review_1.pdf` using Simple, Easy-to-Understand English*

---

## 1. Presentation Assets Generated

| Asset File | Format | Description |
|---|---|---|
| [`sundar_review_1.pdf`](file:///d:/finalyear%20project/sundar_review_1.pdf) | **PDF** | **Exact counterpart to `siva_review_1.pdf`** — all 20 pages in high-resolution vector PDF |
| [`Review_1_Presentation_Siva_Format.pptx`](file:///d:/finalyear%20project/Review_1_Presentation_Siva_Format.pptx) | **PowerPoint** | Clean, editable 20-slide PowerPoint presentation with college template |
| [`Review_1_Presentation_Final_Updated.pptx`](file:///d:/finalyear%20project/Review_1_Presentation_Final_Updated.pptx) | **PowerPoint** | Primary updated presentation copy |
| [`AEGIS_AI_Review_1_Presentation.pptx`](file:///d:/finalyear%20project/AEGIS_AI_Review_1_Presentation.pptx) | **PowerPoint** | Standalone project presentation copy |

---

## 2. Slide-by-Slide Content & Speaking Notes (Simple Words)

---

### Slide 1: Title Slide
- **Department**: DEPARTMENT OF ARTIFICIAL INTELLIGENCE AND DATA SCIENCE
- **Subject Code**: 23EC8701 — Project Work
- **Project Title**: **AEGIS AI: AI-BASED BLOCKCHAIN FRAUD AND RUG PULL DETECTION PLATFORM**
- **Presented By**: S. Meenatchi Sundaram (Reg. No: 421123106029)
- **Supervisor**: Mrs. R. Shalini, M.Tech., (Ph.D.), Assistant Professor, AI&DS
- **Speaking Note**: *"Good morning respected faculty members and my supervisor Mrs. Shalini Mam. Today I am presenting my final year project, AEGIS AI: An AI-Based Blockchain Fraud and Rug Pull Detection Platform."*

---

### Slide 2: Presentation Outline (`2 / 20`)
- **Points**:
  - Introduction
  - Problem Statement & Objectives
  - System Flow Diagram (User Point of View Architecture)
  - Literature Survey (10 papers)
  - Literature Summary & Research Gap
  - Base Paper Study: Overview, Methodology, Algorithm, Results & Limitations
  - Review-I Work Status (Phase-I Completed)
  - Review-II Proposed Modification (Phase-II Extension)
  - Conclusion & References
- **Speaking Note**: *"Here is the outline of my presentation. I will cover our problem statement, literature survey of 10 recent papers, the base paper methodology and its limitations, our completed Review-I status, and our Review-II real-time mempool addition."*

---

### Slide 3: Introduction (`3 / 20`)
- **Broad Field**: Artificial Intelligence and Blockchain Security (FinTech) — using AI to detect financial fraud in decentralized networks.
- **Sub-domain**: Smart Contract Vulnerability & Fraud Detection — automated inspection of contract bytecode, token liquidity, and transactions.
- **Problem Area**: Over $2.8B is stolen annually in crypto rug pulls. Scammers launch malicious tokens with hidden traps (like 99% sell taxes or liquidity theft) that drain investor funds.
- **Project Focus**: AEGIS AI unifies multi-chain RPC telemetry, 13 automated risk features, Random Forest classification, and Explainable AI (XAI) to inspect tokens in sub-150 milliseconds.
- **Objective**: To develop an easy-to-use, real-time fraud defense platform that provides a 0–100 trust score, plain-English explanations, and pre-block trade alerts before money is lost.
- **Speaking Note**: *"In decentralized finance, over $2.8 billion is stolen every year through scam tokens called rug pulls. AEGIS AI uses machine learning to automatically inspect smart contracts across 5 blockchains and gives users an instant risk score before they trade."*

---

### Slide 4: Problem Statement & Objectives (`4 / 20`)
- **Problem Statement**:
  > *Decentralized Finance (DeFi) allows anyone to create tokens without identity verification. Fraudsters exploit this to create hidden backdoors, extreme taxes (up to 99%), and sudden liquidity draining traps (rug pulls). Existing security tools only analyze static code after attacks happen, leaving everyday investors without real-time protection or clear explanations.*
- **Objectives**:
  - To automate smart contract bytecode and liquidity retrieval across 5 EVM networks using RPC nodes.
  - To extract 13 key risk features covering liquidity lock %, creator wallet share, and buy/sell tax traps.
  - To classify smart contracts as Safe, Suspicious, or Malicious using a trained Random Forest classifier.
  - To provide transparent, plain-English risk explanations using Explainable AI (XAI).
  - To deliver an interactive user dashboard with instant pre-trade verdicts and downloadable PDF audit reports.
  - To intercept pending scam transactions in real time using a WebSocket mempool listener before confirmation.
- **Speaking Note**: *"Our main objective is to detect scam tokens before users invest money, explain why the token is dangerous in plain English, and catch attacks in real time."*

---

### Slide 5: System Flow Diagram : User Point of View Architecture (`5 / 20`)
- **Graphic**: High-resolution User Point of View Architecture (`User_Point_of_View_Architecture.png`)
- **The 5 Stages**:
  1. **User Input (Teal)**: Paste token address on ETH, BSC, Polygon, Arbitrum, or Base.
  2. **Dashboard Portal (Blue)**: React 18 UI connects to RPC nodes for sub-150ms bytecode extraction.
  3. **3 Orange Intelligence Cards**:
     - *Threat Scoreboard*: 0 to 100 Risk Gauge.
     - *Explainable AI (XAI)*: Human-readable explanations of detected risks.
     - *Contract Heuristics*: Liquidity locks and developer wallet behavior.
  4. **Actionable Decision (Navy)**: Safe / Avoid verdict and one-click PDF audit dossier download.
  5. **Phase-II Mempool Guard (Red Dotted)**: WebSocket listener intercepts pending liquidity drain attacks before the block is mined.
- **Speaking Note**: *"This diagram represents AEGIS AI entirely from the user's perspective. The user pastes an address, our system scans 13 features, gives a clear 0-100 score with plain English reasons, and lets them download a verified PDF audit report."*

---

### Slide 6 & 7: Literature Survey (10 Papers) (`6 / 20` & `7 / 20`)
Summary of 10 recent peer-reviewed papers:
1. **Chen et al. (IEEE TSE 2024)**: CRPWarner static CFG analysis; 91.80% precision; misses live DEX liquidity.
2. **Xia et al. (Elsevier 2025)**: DEX transaction data with Random Forest; limited to Uniswap V3 on Ethereum.
3. **Mazorra et al. (Elsevier 2025)**: Meme coin rug pull detection (>98%); checksums bypassed by code tweaks.
4. **Kumar & Sharma (IEEE 2024)**: ML transaction fraud detection (98.20%); generic, not DeFi-specific.
5. **Zhang et al. (Elsevier 2024)**: Wide & Deep NN on opcodes; targets reentrancy, misses liquidity theft.
6. **Farrugia et al. (IEEE Access 2023)**: Illicit account detection on Ethereum; misses newly deployed factory contracts.
7. **Torres et al. (USENIX 2021)**: ConFuzzius hybrid fuzzer; high coverage but very slow (minutes per contract).
8. **Permenev et al. (ACM CCS 2020)**: VerX formal verification; requires manual mathematical specifications.
9. **Feist et al. (IEEE/ACM 2019)**: Slither static AST linter; fast, but high false alarms and no ML score.
10. **Gudgeon et al. (IEEE S&P 2020)**: DeFi attack taxonomy; theoretical study with no automated tool.

---

### Slide 8: Literature Summary (`8 / 20`)
- `=>` Reported accuracies across papers range from ~85% to 98.2%, using static CFGs, fuzzing, and ML models.
- `=>` Static tools (Slither, CRPWarner) inspect code rules in **complete isolation** from live DEX liquidity reserves.
- `=>` Current machine learning models produce **black-box probabilities** without Explainable AI feature attribution.
- `=>` Most systems are **single-chain isolated** (Ethereum only), leaving Layer-2 chains (BSC, Polygon, Arbitrum, Base) unprotected.
- `=>` Very few studies combine multi-chain RPC verification, 13-feature extraction, Random Forest classification, Explainable AI, and live mempool interception.

---

### Slide 9: Research Gap Identified (`9 / 20`)
1. **Blind to Real-Time DEX Liquidity**: Static analyzers cannot detect if liquidity is unlocked or being drained on Uniswap/PancakeSwap.
2. **Black-Box Decision Confusion**: Existing models show a single number without explaining *why* a token is dangerous.
3. **Single-Chain Ethereum Isolation**: Leaves users on fast, low-cost Layer-2 blockchains completely vulnerable.
4. **Post-Exploit Detection Latency**: Flags scams only after transactions are already confirmed on-chain and money is lost.
5. **Complex Developer Interfaces**: Tools are built for command-line experts, lacking clean dashboards and PDF reports for everyday users.

---

### Slide 10: Base Paper Overview (`10 / 20`)
- **Authors / Journal / Year**: Y. Chen, J. Xia, X. Hu, and Y. Liu / *IEEE Transactions on Software Engineering (IEEE TSE)* / 2024.
- **Title**: *CRPWarner: Warning the Risk of Contract-Related Rug Pull in DeFi Smart Contracts*.
- **Objectives**: Detect contract rug pulls directly from EVM bytecode without source code; identify hidden fee traps, owner withdrawal overrides, and fake token burns.
- **Methodology**: EVM Bytecode Disassembly ➔ Basic Block Partitioning ➔ CFG Path Traversal ➔ Static Pattern Matching.

---

### Slide 11: Base Paper Methodology (`11 / 20`)
- **Block Diagram**: Shows the 4-stage pipeline of CRPWarner (Teal ➔ Blue ➔ 3 Orange ➔ Navy).
- **Core Pipeline**: Smart Contract Bytecode ➔ Opcode Disassembly ➔ Basic Block Construction ➔ Control Flow Graph (CFG) Traversal ➔ Malicious Pattern Matching ➔ Rug Pull Risk Classification.

---

### Slide 12: Base Paper Algorithm / Flow Chart (`12 / 20`)
- **Step 1**: Download verified EVM bytecode from Etherscan API.
- **Step 2**: Parse binary bytecode into sequential opcodes (PUSH, JUMP, SLOAD, SSTORE).
- **Step 3**: Divide opcodes into basic blocks using JUMP and JUMPI boundaries.
- **Step 4**: Construct a directed Control Flow Graph (CFG) representing execution branching.
- **Step 5**: Traverse paths to inspect state-variable write permissions (SSTORE) and `onlyOwner` modifiers.
- **Step 6**: Match paths against 3 exploit patterns: Fee modification traps, unconstrained withdrawals, and fake burns.
- **Step 7**: Output binary classification: Malicious vs. Benign.

---

### Slide 13: Base Paper Results (`13 / 20`)
- **Etherscan Contracts Evaluated**: 12,480 Smart Contracts
- **Malicious Contracts Found**: 1,324 Rug Pull Contracts
- **Precision**: 91.80% | **Recall**: 89.40% | **F1-Score**: 90.60%
- **Average Scan Latency**: 4.2 seconds per contract

---

### Slide 14: Base Paper Results : Key Limitations (`14 / 20`)
- **Static Analysis Only**: Checks code once at deployment; cannot detect subsequent liquidity theft.
- **No DEX Liquidity Tracking**: Completely blind to liquidity locks and pool balances on Uniswap/PancakeSwap.
- **Binary Black-Box Output**: Only outputs "Malicious" or "Benign" with no feature explanations or 0–100 score.
- **Single-Chain Ethereum Only**: Works only on Ethereum mainnet, leaving Layer-2 chains unprotected.
- **No Real-Time Mempool Interception**: Operates offline after blocks are mined; cannot intercept pending attacks.

---

### Slide 15: Review-I: Work Status (`15 / 20`)
- **1. Data Preparation & 13-Feature Engineering — [Completed (100%)]**: Extracted 13 on-chain risk features (liquidity lock %, developer %, whale entropy, and buy/sell taxes) from real DeFi exploits (Squid Game, AnubisDAO, SudoRare).
- **2. Machine Learning Model Training — [Completed (100%)]**: Random Forest champion model trained with Stratified K-Fold CV; achieved **96.45% accuracy** and **0.9645 F1-Score**.
- **3. Multi-Chain EVM RPC Telemetry — [Completed (100%)]**: Implemented `eth_getCode` across 5 blockchains (Ethereum, BSC, Polygon, Arbitrum, Base) with sub-150ms response times.
- **4. Cyber UI, Explainable AI & PDF Dossier — [Completed (100%)]**: React 18 frontend with SHAP waterfall explanations, Honeypot sandbox, and one-click PDF security reports.
- **Remaining for Review-II (~20%)**:
  - WebSocket mempool listener for real-time pending transaction interception.
  - Automated EVM bytecode decompiler for unverified closed-source contracts.
  - 5–10 real-world trader testing trials and final documentation.

---

### Slide 16: Proposed Review-II Modification (`16 / 20`)
- **Block Diagram**: Shows the Review-II Architecture with the **Red Dotted Box** (`NEW: PHASE-II MODULE`).
- **New Additions**:
  - *Mempool Zero-Day Tx Listener*: Detects pending `removeLiquidity()` calls in the transaction pool.
  - *Automated Bytecode Decompiler*: Generates CFGs for unverified contracts.
  - *WebSocket Push Alerts*: Warns users BEFORE the malicious transaction confirms on-chain.

---

### Slide 17: Review-II Algorithm / Flow Chart Modification (`17 / 20`)
- **Step 1–5 (Base Paper Flow — Unchanged)**: Multi-Chain RPC Bytecode Check ➔ 13-Feature Extraction ➔ Random Forest Classification ➔ Explainable AI Attribution ➔ Risk Score Generation.
- **PHASE-II MODIFIED STEP (New)**:
  - **Step 6 (Modified)**: Connect WebSocket JSON-RPC filter to node mempools to monitor pending transactions calling `removeLiquidity()` or tax changes.
  - **Step 7 (Modified)**: Integrate automated EVM bytecode disassembler to extract CFGs for unverified closed-source smart contracts.
  - **Step 8 (Modified)**: Compute real-time cross-chain liquidity depth and holder distribution entropy across 5 EVM blockchains.
  - **Step 9 (Modified)**: Execute simulated zero-day buy/sell swaps in an isolated sandbox to detect dynamic transfer fee traps.
  - **Step 10 (Modified)**: Push instant browser alerts and compile cryptographic PDF audit reports before pending attacks confirm on-chain.

---

### Slide 18: Conclusion (`18 / 20`)
- **Base Paper Summary**: CRPWarner established strong static CFG analysis (90.6% F1), but is limited to static analysis on Ethereum.
- **Review-I Completed Work**: Successfully built ~80% of AEGIS AI: 13-feature extraction, 96.45% accuracy Random Forest model, 5-chain RPC support, and Explainable AI UI.
- **Research Gaps Resolved**: Connected static analysis with live DEX liquidity tracking and plain-English XAI explanations.
- **Review-II Proposed Innovation**: Real-time mempool WebSocket listener to intercept pending liquidity removal transactions before blocks are mined.
- **Next Steps**: Conduct 5–10 user usability trials, test unverified contract decompilation, and finalize project report.

---

### Slide 19: References (`19 / 20`)
- 10 standardized IEEE / Elsevier peer-reviewed citations formatted to IFET department standards.

---

### Slide 20: Thank you (`20 / 20`)
- **Presented by**: S. Meenatchi Sundaram (421123106029)
- **Supervisor**: Mrs. R. Shalini, AP / AI&DS
- **Department**: Artificial Intelligence and Data Science, IFET College of Engineering
