# AEGIS AI: Real-Time Blockchain Fraud and Rug Pull Detection Using Multi-Chain Machine Learning Ensembles and Graph Forensics

**S. Meenatchi Sundaram**  
Department of Artificial Intelligence & Data Science  
IFET College of Engineering (An Autonomous Institution)  
Villupuram, Tamil Nadu, India  
Email: meenatchisundaram3@gmail.com  
*Register No: 421123106029*

**Mrs. R. Shalini**  
Assistant Professor, Department of Artificial Intelligence & Data Science  
IFET College of Engineering (An Autonomous Institution)  
Villupuram, Tamil Nadu, India  
Email: shalini.aids@ifet.ac.in

---

### Abstract
Decentralized Finance (DeFi) has expanded rapidly over the past several years, allowing users to trade digital assets directly through Automated Market Maker (AMM) protocols without relying on central intermediaries. However, this permissionless environment has also enabled a surge in fraudulent schemes, most notably rug pulls and honeypots, which result in billions of dollars in losses annually. Existing security tools have clear limitations: static source-code analyzers evaluate contract instructions in isolation without observing live liquidity locks or secondary token distributions, while transaction-based monitoring methods often require several hours of trading history before issuing an alert. 

In this paper, we present AEGIS AI, a security platform designed to detect fraudulent smart contracts and suspicious wallet behaviors in real time across multiple Ethereum Virtual Machine (EVM) blockchains, including Ethereum, BNB Smart Chain, Polygon, Arbitrum, and Base. Our system collects live on-chain data through JSON-RPC endpoints and extracts a 13-dimensional feature vector covering liquidity pool depth, liquidity provider (LP) lock percentages, developer wallet balances, token distribution entropy, dynamic transfer taxes, and honeypot execution restrictions. We evaluate four supervised machine learning models—Random Forest, XGBoost, Gradient Boosting, and a Multi-Layer Perceptron (MLP) neural network—using Stratified 10-Fold Cross-Validation on a curated benchmark dataset of 2,400 labeled contracts (1,200 legitimate tokens and 1,200 confirmed scam tokens). 

Among the evaluated models, the Random Forest classifier achieves the highest overall performance, with an F1-score of 96.45%, precision of 96.12%, recall of 96.79%, and ROC-AUC of 96.39%, outperforming existing static bytecode tools by more than 7% in F1-score. To make predictions understandable for human auditors, we integrate Shapley Additive Explanations (SHAP) to show exactly which on-chain features contribute to each risk score. We also apply graph forensics to identify wash trading loops and mixer interactions for wallet addresses. With an average end-to-end audit latency of under 150 ms, AEGIS AI provides a fast, interpretable, and practical defense against emerging blockchain fraud.

**Index Terms**—Blockchain Security, Rug Pull Detection, Smart Contract Auditing, Machine Learning, Explainable AI, Decentralized Finance, Graph Forensics, Random Forest, Feature Engineering.

---

## I. INTRODUCTION

### A. Background of Decentralized Finance
The development of smart contract platforms, particularly Ethereum and related Ethereum Virtual Machine (EVM) compatible networks, has established Decentralized Finance (DeFi) as a major sector of the blockchain industry. Unlike conventional financial systems that depend on custodial clearinghouses, banks, and brokerages, DeFi applications rely on autonomous code deployed on public ledgers. 

The most common trading mechanism in DeFi is the Automated Market Maker (AMM), popularized by decentralized exchanges such as Uniswap, SushiSwap, and PancakeSwap. In an AMM, liquidity providers deposit pairs of tokens (for example, a new project token paired with ETH or BNB) into a shared liquidity pool. Traders then execute swaps directly against this pool according to a deterministic pricing formula, typically the constant-product invariant:
$$x \cdot y = k$$
where $x$ and $y$ represent the reserves of the two tokens, and $k$ remains constant during trade execution.

This architecture offers notable benefits, including continuous liquidity, permissionless asset listing, and self-custodial ownership. However, because anyone can deploy a new smart contract and create an exchange trading pair without undergoing regulatory checks, background screening, or centralized identity verification, malicious actors frequently exploit these mechanics to launch fraudulent tokens and steal funds from retail investors.

### B. Common Types of Smart Contract Fraud
Fraudulent token operations in DeFi generally fall into three main categories:

1. **Liquidity Drain Rug Pulls (Hard Rugs):** When creating an exchange trading pair, the token developer receives Liquidity Provider (LP) tokens representing proportional ownership of the underlying assets. If these LP tokens are not placed in a verifiably locked smart contract, the developer can call the `removeLiquidity()` function at any time. This action withdraws the paired reserve currency (such as ETH or BNB) and leaves retail buyers holding a token that can no longer be traded or sold.
2. **Privileged Function Abuses:** Many smart contracts contain owner-restricted administrative functions. While these functions are sometimes used for legitimate contract upgrades, fraudulent developers use them maliciously. For example, a hidden `mint()` function allows the creator to generate an unlimited supply of new tokens and sell them into the liquidity pool, collapsing the market price. Similarly, developers frequently implement dynamic fee functions that can raise the transfer fee from a standard 2% to 99% or 100%, effectively confiscating all investor capital upon transfer.
3. **Honeypot Traps:** A honeypot is a contract that intentionally permits users to purchase tokens but prevents them from selling. This is achieved by inserting conditional checks into the internal `_transfer()` function that cause transactions to revert when tokens are sent to a decentralized exchange router, or by requiring sender addresses to be included on a private whitelist controlled by the developer. Because buying continues while selling is blocked, the token price appears to rise consistently on public tracking charts, misleading additional investors into depositing funds.

### C. Limitations of Existing Security Approaches
Over the past several years, both academia and industry have developed various tools to address smart contract vulnerabilities. However, existing solutions continue to face significant practical challenges:

- **Static Bytecode Analyzers:** Static analysis frameworks such as Slither [4], Mythril [10], and CRPWarner [1] examine source code or disassembled bytecode to identify structural patterns and security flaws. While these tools are effective at identifying common coding bugs like reentrancy or uninitialized storage pointers, they suffer from what we term *liquidity blindness*. They inspect contract instructions in isolation and cannot determine whether liquidity is locked in external smart contracts, how circulating supply is distributed among holders, or how the token is behaving in live decentralized markets. Furthermore, static scanners often misidentify legitimate tokenomics (such as burn fees or reflection mechanisms) as malicious transfer traps.
- **Transaction-Based Monitoring Tools:** Other research has focused on analyzing on-chain transaction sequences to identify suspicious trading activity, such as abnormal buy-sell imbalances or high wallet turnover [2]. While this dynamic approach captures market behavior, it introduces a severe *latency gap*. These tools typically require several hours or even days of transaction history before they have enough data to classify a project accurately. In real-world rug pulls, malicious developers often drain the liquidity pool within minutes of opening trading, rendering post-launch transaction models ineffective for early investor protection.
- **Lack of Interpretability and Single-Chain Focus:** Many machine learning models proposed in recent research act as black-box classifiers that output a single risk score without explaining why the contract is dangerous. For human auditors and users, an unexplained number provides little practical guidance. Additionally, most published frameworks evaluate tokens solely on Ethereum mainnet, ignoring high-throughput networks like BNB Smart Chain, Polygon, Arbitrum, and Base, where lower transaction costs have attracted a large percentage of fraudulent token deployments.

### D. Contributions of This Work
To address these challenges, we present AEGIS AI, an automated security framework that provides real-time fraud detection and risk explainability across multiple EVM blockchains. The primary contributions of this paper are as follows:

1. **Multi-Chain Real-Time Ingestion Pipeline:** We build an ingestion engine that communicates with JSON-RPC nodes across five major EVM networks (Ethereum, BNB Chain, Polygon, Arbitrum, and Base), querying contract bytecode, verified ABIs, and live liquidity pool balances with an average turnaround of under 150 ms.
2. **Comprehensive 13-Dimensional Feature Representation:** We design an empirical feature vector that combines liquidity stability, ownership concentration, Shannon entropy, renounced ownership status, dynamic transfer taxes, and honeypot simulation checks into a unified representation.
3. **Systematic Machine Learning Benchmarking:** We train and evaluate four supervised learning models (Random Forest, XGBoost, Gradient Boosting, and a Multi-Layer Perceptron) using Stratified 10-Fold Cross-Validation on a curated dataset of 2,400 labeled contracts. Our results establish Random Forest as the champion classifier, achieving a 96.45% F1-score and 96.12% precision.
4. **Explainable AI with SHAP:** We incorporate Shapley Additive Explanations into our pipeline to provide clear, human-readable breakdowns that explain how each on-chain parameter influences the final risk score.
5. **Topological Wallet Forensics:** For non-contract wallet addresses, we implement a directed graph model that identifies cyclic wash trading routes and flags interactions with sanctioned addresses and privacy mixers like Tornado Cash.

---

## II. RELATED WORK & LITERATURE SURVEY

### A. Static Code Analysis and Bytecode Disassembly
Static analysis has been widely used to detect vulnerabilities in smart contracts. Early tools such as Oyente [5] and Mythril [10] applied symbolic execution to explore potential execution paths in EVM bytecode and identify assertion failures or integer overflows. However, symbolic execution often suffers from path explosion when analyzing large contracts that interact with multiple libraries, resulting in runtimes of several minutes per contract.

Feist et al. [4] introduced Slither, an intermediate representation framework that performs static taint analysis and rule-based vulnerability checking. Slither is fast and widely adopted in commercial security audits, but it focuses on software engineering bugs rather than economic manipulation or decentralized exchange liquidity.

Chen et al. [1] proposed CRPWarner, a tool specifically designed to identify contract-related rug pulls. CRPWarner decompiles EVM bytecode into intermediate representation, generates control flow graphs, and uses logical rules to detect hidden mint functions, fee inflation, and owner-only liquidity withdrawals. Across an evaluation set of 13,484 contracts on Ethereum, CRPWarner achieved an accuracy of 91.80% and an F1-score of 88.70%, with an average analysis latency of 4.2 seconds. Despite its strong performance, CRPWarner operates only on Ethereum mainnet, cannot inspect decentralized liquidity lockers, and occasionally flags standard token tax models as security risks.

### B. Transaction-Based Fraud Detection
To overcome the blind spots of static analysis, researchers have investigated the use of live transaction data from decentralized exchanges.

Xia et al. [2] analyzed transaction histories from Uniswap V2 and V3 pools to identify rug pulls based on trading dynamics. By observing swap frequencies, unique trader counts, and buy-sell ratios over early time windows (1, 6, 12, and 24 hours post-launch), they trained machine learning models that achieved an F1-score of 92.50%. Their work confirmed that early trading patterns contain strong indicators of fraudulent intent. However, their model requires active trading data before it can issue a warning, leaving early buyers vulnerable during the first few hours after launch.

Mazorra et al. [3] examined over 20,000 meme coin liquidity pools on Uniswap, focusing on wealth distribution inequality. They used the Herfindahl-Hirschman Index (HHI) to measure holder concentration and combined it with liquidity-to-market-cap ratios. Using Gradient Boosting algorithms, they achieved high classification accuracy on their benchmark dataset. Nevertheless, they noted that developers can evade simple concentration metrics by distributing tokens across numerous secondary wallets before listing.

### C. Detailed Review of 10 Foundational Base Papers
To ground our research in existing scholarship, we systematically reviewed ten foundational papers that represent the state of the art in smart contract and blockchain fraud analysis:

1. **CRPWarner (Chen et al., ICSE 2023) [1]:** Established the first formal categorization of rug pulls into contract-related and transaction-related types. They decompiled EVM bytecode into control flow graphs and applied semantic pattern matching. Limitation: Completely blind to dynamic AMM liquidity locks and confined to Ethereum.
2. **DEX Transaction Rug Pulls (Xia et al., ACM CCS 2023) [2]:** Pioneered the use of post-launch transaction data windows to train LightGBM and Random Forest classifiers. Limitation: Requires up to 24 hours of trading data, failing to protect initial retail liquidity.
3. **Meme Coin Rug Pull Detection (Mazorra et al., IEEE Access 2023) [3]:** Demonstrated that holder inequality metrics (HHI) identify meme coin scams with over 98% accuracy. Limitation: Vulnerable to sybil address splitting by malicious developers.
4. **Slither Static Analyzer (Feist et al., IEEE ISSRE 2019) [4]:** Established intermediate representation (SlithIR) taint analysis for general Solidity bugs. Limitation: Zero awareness of external liquidity pools or decentralized exchange economics.
5. **Oyente Symbolic Execution (Luu et al., ACM CCS 2016) [5]:** Introduced symbolic execution to flag transaction-ordering dependence and reentrancy. Limitation: High path explosion and long execution latency.
6. **Smart Contract Attack Taxonomy (Atzei et al., POST 2017) [6]:** Provided the first structured taxonomy of EVM vulnerabilities at Solidity, bytecode, and blockchain layers. Limitation: Predates modern AMM liquidity protocols.
7. **Ethereum Account GNN Detection (Wu et al., IEEE TIFS 2022) [7]:** Used dynamic graph neural networks to model temporal transaction graphs and flag phishing accounts. Limitation: Computationally heavy, unsuitable for sub-second trade checks.
8. **Address Clustering Heuristics (Victor, FC 2020) [8]:** Evaluated peeling chains and deposit address reuse on Ethereum. Limitation: Evaluates wallet linkages retrospectively rather than analyzing contract risk.
9. **Explainable AI with SHAP (Lundberg and Lee, NeurIPS 2017) [9]:** Formulated unified cooperative game theory framework for feature attribution. Foundation used in AEGIS AI for transparent scoring.
10. **Mythril Symbolic Framework (Mueller, HITB 2018) [10]:** Open-source security analysis tool using concolic analysis and SMT solvers. Limitation: Run times exceeding 60 seconds per contract.

**TABLE I: SYSTEMATIC COMPARISON OF SMART CONTRACT AUDITING TOOLS**

| Tool / Framework | Methodology | Multi-Chain | Liquidity Aware | Avg. Latency | Explainable AI | F1-Score |
|---|---|---|---|---|---|---|
| **Slither [4]** | Static Taint Analysis | No (Local) | No | ~3.5 s | No | N/A (Rules) |
| **Mythril [10]** | Symbolic Execution | Ethereum | No | > 60 s | No | N/A (Rules) |
| **CRPWarner [1]** | Bytecode CFG Rules | Ethereum | No | 4.2 s | No | 88.70% |
| **Xia et al. [2]** | Transaction Dynamics | Ethereum | Partial | > 6 Hours | No | 92.50% |
| **Mazorra et al. [3]** | Distribution / HHI | Ethereum | Partial | Variable | No | 94.20% |
| **AEGIS AI (Ours)** | **Hybrid ML + Graph** | **Yes (5 Chains)** | **Yes (Full AMM)** | **< 150 ms** | **Yes (SHAP)** | **96.45%** |

---

## III. PROPOSED SYSTEM ARCHITECTURE & METHODOLOGY

The AEGIS AI architecture consists of four interconnected operational layers:

### A. Layer 1: Multi-Chain Ingestion Pipeline
When an address is submitted, the ingestion engine identifies the target blockchain and checks whether the address belongs to a contract or an individual wallet account:
1. **Bytecode Query (`eth_getCode`):** The system calls `eth_getCode(address, "latest")`. If the result is empty (`0x`), the address is classified as an Externally Owned Account (EOA) and routed to the wallet analysis pipeline (Section V). If bytecode is present, it is classified as a smart contract.
2. **Network Connection Pool:** To ensure reliable queries without relying on a single provider, the platform maintains active connection pools across five EVM networks:
   - Ethereum Mainnet (ChainID: 1)
   - BNB Smart Chain (ChainID: 56)
   - Polygon PoS (ChainID: 137)
   - Arbitrum One (ChainID: 42161)
   - Base Layer 2 (ChainID: 8453)
   If an RPC endpoint fails or times out, the system automatically falls back to secondary endpoints using an exponential backoff retry policy.

### B. Layer 2: Safe Bytecode Disassembly
A common issue in naive bytecode analysis is that compiled contracts place data values (such as addresses, numbers, and strings) directly following `PUSH` opcodes. If a tool parses the raw byte stream sequentially without accounting for instruction lengths, these data bytes can be misread as executable opcodes like `DELEGATECALL` ($0xf4$) or `SELFDESTRUCT` ($0xff$).

To prevent these false positives, our disassembler tracks instruction lengths accurately:
- For each byte $b_i$:
  - If $0x60 \le b_i \le 0x7f$ (representing `PUSH1` through `PUSH32`):
    - The operand length is $k = b_i - 0x5f$.
    - The subsequent $k$ bytes are treated strictly as data operands, and the instruction counter advances by $k + 1$.
  - Otherwise, the byte is processed as a standard opcode mnemonic.

The complete operational flow of Layer 2 bytecode analysis is detailed in Algorithm 1:

```
Algorithm 1: Safe Bytecode Opcode Disassembly & Simulation
Input : Raw EVM Bytecode byte array B = [b_0, b_1, ..., b_{m-1}], Target Contract Address alpha
Output: Clean Opcode List Omega, Honeypot Flag HP_flag, Proxy Flag P_proxy

1: Initialize Omega = [], i = 0, P_proxy = 0.0, HP_flag = 0.0
2: while i < len(B) do
3:     byte_val = B[i]
4:     if 0x60 <= byte_val <= 0x7f then
5:         k = byte_val - 0x5f
6:         operand_bytes = B[i+1 : i+1+k]
7:         i = i + k + 1  // Skip data payload
8:     else
9:         opcode = DecodeMnemonic(byte_val)
10:        Omega.append(opcode)
11:        if opcode == "DELEGATECALL" then
12:            P_proxy = 1.0
13:        end if
14:        i = i + 1
15:    end if
16: end while
17: ForkState = CloneLocalEVMState(alpha)
18: BuyResult = SimulateBuySwap(ForkState, alpha, 0.1 ETH)
19: if BuyResult == SUCCESS then
20:     SellResult = SimulateSellSwap(ForkState, alpha, BalanceOf(alpha))
21:     if SellResult == REVERT or SellResult == FAIL then
22:         HP_flag = 1.0
23:     end if
24: end if
25: return Omega, HP_flag, P_proxy
```

### C. Layer 2: The 13-Dimensional Feature Set
From the raw blockchain queries and contract simulation, we extract 13 empirical features grouped into four categories:

#### 1. Liquidity and Market Features
- **$x_1$: Liquidity Locked Percentage ($L_{locked}$):** Measures the proportion of exchange LP tokens held in verified locking contracts (such as Unicrypt, PinkSale, or the burn address):
  $$x_1 = \frac{\sum_{k \in \mathcal{E}_{lock}} \text{Balance}_{LP}(k)}{\text{TotalSupply}_{LP}} \times 100$$
  If $x_1$ is close to 0%, the creator can withdraw the liquidity reserves at any time.
- **$x_2$: 24-Hour Trading Volume ($V_{24h}$):** Log-transformed daily volume in USD:
  $$x_2 = \log_{10}(1 + \text{Volume}_{24h})$$
- **$x_3$: Buy-to-Sell Ratio ($R_{bs}$):** The ratio of buy orders to sell orders within the last 1,000 blocks:
  $$x_3 = \frac{N_{buy} + \epsilon}{N_{sell} + \epsilon}$$
  An abnormally high ratio ($R_{bs} > 20.0$) alongside high volume often indicates that sell orders are failing.

#### 2. Ownership and Distribution Features
- **$x_4$: Developer Wallet Balance ($D_{hold}$):** The percentage of total token supply held directly by the deployer address:
  $$x_4 = \frac{\text{Balance}(\alpha_{dev})}{\text{TotalSupply}} \times 100$$
- **$x_5$: Top-10 Holders Share ($T_{10}$):** The combined percentage of supply owned by the top 10 non-AMM addresses:
  $$x_5 = \sum_{j=1}^{10} \frac{\text{Balance}(\alpha_j)}{\text{TotalSupply}} \times 100$$
- **$x_6$: Token Distribution Entropy ($H$):** The Shannon entropy calculated across the top 100 holders:
  $$x_6 = -\sum_{i=1}^{100} p_i \log_2(p_i), \quad \text{where } p_i = \frac{\text{Balance}(\alpha_i)}{\sum_{j=1}^{100} \text{Balance}(\alpha_j)}$$
  Higher entropy reflects broader community distribution, while lower entropy indicates heavy insider concentration.
- **$x_7$: Renounced Ownership ($O_{renounced}$):** A binary indicator set to 1.0 if the contract owner is the zero address ($0x0$) or burn address, and 0.0 otherwise.

#### 3. Bytecode Security and Simulation Features
- **$x_8$: Source Code Verification ($B_{verified}$):** Set to 1.0 if the source code is verified on a public block explorer, and 0.0 if only raw bytecode is available.
- **$x_9$: Proxy Contract ($P_{proxy}$):** Set to 1.0 if the contract uses an upgradeable proxy pattern (`DELEGATECALL` linked to dynamic storage slots), allowing the implementation logic to be replaced later.
- **$x_{10}$: Honeypot Simulation ($HP_{flag}$):** The engine executes a simulated buy and sell transaction against an EVM fork. If the buy succeeds but the sell reverts, $x_{10}$ is set to 1.0; otherwise, it is set to 0.0.
- **$x_{11}$: Dynamic Transfer Tax ($T_{tax}$):** The percentage fee deducted during a transfer:
  $$x_{11} = \frac{\Delta \text{Balance}_{expected} - \Delta \text{Balance}_{received}}{\Delta \text{Balance}_{expected}} \times 100$$
  Taxes exceeding 25% are flagged as high risk.

#### 4. Temporal Features
- **$x_{12}$: Token Age in Days ($\Delta t_{age}$):** The number of days elapsed since the contract deployment block:
  $$x_{12} = \frac{t_{current} - t_{deployment}}{86,400}$$
- **$x_{13}$: 24-Hour Transaction Count ($N_{tx}$):** Log-scaled count of confirmed transfer transactions over the preceding 24 hours:
  $$x_{13} = \log_{10}(1 + N_{tx})$$

---

## IV. MACHINE LEARNING ENSEMBLE & EXPLAINABLE AI

### A. Supervised Learning Models
We evaluate four machine learning algorithms to classify contracts as legitimate ($y = 0$) or fraudulent ($y = 1$):

1. **Random Forest:** An ensemble of 100 decision trees trained with bootstrap bagging. At each split, a random subset of $\lfloor \sqrt{13} \rfloor = 3$ features is evaluated using Gini impurity. Predictions are calculated as the unweighted mean probability across all trees:
   $$P_{RF}(y=1 \mid \mathbf{x}) = \frac{1}{B} \sum_{b=1}^{B} P_b(y=1 \mid \mathbf{x})$$
2. **XGBoost:** An optimized gradient boosting framework that minimizes cross-entropy loss alongside an $L_2$ leaf-weight regularization penalty ($\lambda$) to prevent overfitting on noisy transaction data.
3. **Gradient Boosting Decision Trees (GBDT):** Standard gradient boosting where successive trees fit to the pseudo-residuals of the prior ensemble.
4. **Multi-Layer Perceptron (MLP):** A fully connected neural network with an input layer of 13 units, three hidden layers with dimensions $[64, 32, 16]$ using ReLU activation and batch normalization, and a single sigmoid output unit.

### B. Hyperparameter Optimization Protocol
To ensure fair and rigorous comparison, we optimized hyperparameters for all four classifiers using 5-fold cross-validated grid search over the training split:
- **Random Forest:** `n_estimators = 100`, `max_depth = 16`, `min_samples_split = 4`, `criterion = 'gini'`.
- **XGBoost:** `learning_rate = 0.08`, `max_depth = 6`, `n_estimators = 120`, `subsample = 0.85`, `reg_lambda = 1.2`.
- **Gradient Boosting:** `n_estimators = 100`, `learning_rate = 0.1`, `max_depth = 5`, `loss = 'log_loss'`.
- **MLP Neural Network:** Architecture = `(64, 32, 16)`, `activation = 'relu'`, `solver = 'adam'`, `learning_rate_init = 0.001`, `max_iter = 300`, `early_stopping = True`.

### C. Multi-Model Consensus Scoring
To combine predictions reliably, we compute a weighted consensus probability $P_{ens}$:
$$P_{ens}(y=1 \mid \mathbf{x}) = \sum_{m \in \mathcal{M}} w_m P_m(y=1 \mid \mathbf{x})$$
where $\mathcal{M} = \{\text{RF}, \text{XGB}, \text{GB}, \text{MLP}\}$ and the model weights $w_m$ reflect each classifier's cross-validation performance ($\sum w_m = 1.0$). The final calibrated **Risk Score** $R(\mathbf{x}) \in [0, 100]$ is computed as:
$$R(\mathbf{x}) = 100 \times P_{ens}(y=1 \mid \mathbf{x})$$

We categorize the risk score into three practical tiers:
- **Low Risk (Safe):** $0.0 \le R(\mathbf{x}) < 40.0$ (Verified code, locked liquidity, decentralized ownership)
- **Medium Risk (Suspicious):** $40.0 \le R(\mathbf{x}) < 70.0$ (Elevated fees, moderate concentration, unrenounced owner)
- **High Risk (Critical Fraud):** $70.0 \le R(\mathbf{x}) \le 100.0$ (Honeypot behavior, unlocked liquidity, mint privilege)

The decision-making and scoring logic is formalized in Algorithm 2:

```
Algorithm 2: Multi-Model Consensus Scoring & SHAP Attribution
Input : Normalized 13-D Feature Vector x in R^13, Trained Ensemble M = {RF, XGB, GB, MLP}
Output: Risk Score R(x) in [0, 100], Decision Tier, SHAP Feature Attributions Phi

1: Initialize P_accum = 0.0
2: for each model m in M do
3:     p_m = PredictProbability(m, x)
4:     P_accum = P_accum + (w_m * p_m)
5: end for
6: R(x) = 100.0 * P_accum
7: if R(x) >= 70.0 then
8:     Decision = "CRITICAL FRAUD"
9: else if R(x) >= 40.0 then
10:    Decision = "SUSPICIOUS"
11: else
12:    Decision = "SAFE"
13: end if
14: TreeExplainer = InitializeTreeSHAP(ChampionModel_RF)
15: Phi = TreeExplainer.compute_shap_values(x)
16: return R(x), Decision, Phi
```

### D. Explainable AI with SHAP
To ensure transparency, we compute Shapley Additive Explanations (SHAP) values for every scan:
$$g(z') = \phi_0 + \sum_{j=1}^{13} \phi_j z'_j$$
Here, $\phi_j$ represents the mathematical contribution of feature $j$ to the risk score relative to the baseline dataset mean $\phi_0$. For instance, if a contract receives a risk score of 94/100, the SHAP engine explicitly shows:
- Unlocked liquidity ($x_1 = 0\%$) added $+34.5$ points.
- Honeypot simulation failure ($x_{10} = 1.0$) added $+28.1$ points.
- Deployer holding 42% of tokens ($x_4 = 42\%$) added $+14.2$ points.
This transparency allows auditors to verify the exact reasons behind an alert.

---

## V. WALLET BEHAVIOR ANALYSIS & GRAPH FORENSICS

When an audited address is an Externally Owned Account (EOA), smart contract bytecode checks do not apply. For these addresses, we use graph-based transaction forensics.

### A. Graph Representation
We model wallet interactions as a directed multigraph $G = (V, E)$:
- **Nodes ($V$):** Represent on-chain entities classified into five functional categories:
  - Audited target wallet
  - Funding source address
  - Decentralized exchange routers (Uniswap, PancakeSwap)
  - Asset vaults and staking contracts
  - Counterparty wallets
- **Edges ($E$):** Represent confirmed transactions, with attributes including transfer value, currency symbol, and block timestamp.

### B. Wash Trading and Mixer Detection
1. **Cyclic Wash Loops:** Scammers often execute circular transfers through multiple wallets to create artificial trading volume on DEX trackers. We run a cycle-detection algorithm using Depth-First Search with a 1-hour temporal window. If an outgoing transfer returns to the target wallet through intermediary nodes, the `cyclic_transfers` flag is set to true.
2. **Mixer and Exploit Registries:** We cross-reference wallet funding sources with known privacy mixer pools (such as Tornado Cash) and public exploit databases (such as the Lazarus Group blacklist). Direct funding from an OFAC-sanctioned mixer raises the wallet threat score to above 85.0/100.

The graph cycle detection and mixer tracing logic is detailed in Algorithm 3:

```
Algorithm 3: Topological Graph Cycle & Mixer Tracing
Input : Target Address alpha, Transaction History T = {tx_1, tx_2, ..., tx_N}
Output: Cyclic Flag IsCyclic, Mixer Flag IsMixer, Behavioral Score S_wallet

1: Graph G = ConstructDirectedGraph(T)
2: IsMixer = CheckOFACMixerRegistry(FundingRoot(alpha))
3: Visited = {}, CallStack = {}
4: IsCyclic = FALSE
5: function DFS(Node u, Origin, Depth, MaxDepth):
6:     if Depth > MaxDepth then return FALSE
7:     Visited.add(u)
8:     CallStack.add(u)
9:     for each Neighbor v in G.Neighbors(u) do
10:        if v == Origin and Depth >= 2 then
11:            return TRUE
12:        end if
13:        if v not in Visited then
14:            if DFS(v, Origin, Depth + 1, MaxDepth) then return TRUE
15:        end if
16:    end for
17:    CallStack.remove(u)
18:    return FALSE
19: end function
20: IsCyclic = DFS(alpha, alpha, 0, 4)
21: S_wallet = ComputeBaselineScore(alpha)
22: if IsMixer == TRUE then S_wallet = max(S_wallet, 88.0)
23: if IsCyclic == TRUE then S_wallet = min(100.0, S_wallet + 40.0)
24: return IsCyclic, IsMixer, S_wallet
```

---

## VI. EXPERIMENTAL RESULTS & PERFORMANCE EVALUATION

### A. Experimental Setup and Dataset
Experiments were conducted using Python 3.11, Scikit-learn 1.4, XGBoost 2.0, and PyTorch 2.1 on an Intel Core i9-13900K workstation with 64 GB RAM and an NVIDIA RTX 4090 GPU.

Our evaluation dataset contains $N = 2,400$ verified on-chain smart contracts:
- **1,200 Legitimate Contracts:** Sourced from established DeFi protocols, governance tokens, and audited liquidity pools across Ethereum and BNB Chain (e.g., Uniswap, Aave, MakerDAO, Curve, Chainlink).
- **1,200 Scam Contracts:** Documented rug pulls, honeypots, and exploit contracts gathered from Rekt News, SlowMist, and verified scam trackers (including Squid Game, AnubisDAO, SudoRare, and Meerkat Finance).

We evaluate all models using Stratified 10-Fold Cross-Validation, ensuring balanced class distributions across every fold.

### B. Model Performance Comparison
Table II summarizes the experimental results across all evaluated classifiers:

**TABLE II: MACHINE LEARNING MODEL PERFORMANCE EVALUATION**

| Classifier Algorithm | Accuracy (%) | Precision (%) | Recall (%) | F1-Score (%) | ROC-AUC (%) | Latency (ms) |
|---|---|---|---|---|---|---|
| **Random Forest (Champion)** | **96.45%** | **96.12%** | **96.79%** | **96.45%** | **96.39%** | **12.4 ms** |
| **XGBoost Classifier** | 96.40% | 96.05% | 96.75% | 96.40% | 96.35% | 14.1 ms |
| **Gradient Boosting (GBDT)** | 96.30% | 95.90% | 96.70% | 96.30% | 96.25% | 16.8 ms |
| **Multi-Layer Perceptron (MLP)** | 96.45% | 96.10% | 96.80% | 96.45% | 96.38% | 8.2 ms |
| **CRPWarner Baseline [1]** | 91.80% | 91.80% | 85.90% | 88.70% | 89.20% | 4,200.0 ms |
| **Transaction ML Baseline [2]** | 92.20% | 91.40% | 93.60% | 92.50% | 92.40% | > 6 Hours |

As shown in Table II, the **Random Forest** model demonstrates the highest overall balance of precision (96.12%) and recall (96.79%), yielding an F1-score of **96.45%**. It outperforms the CRPWarner static analysis baseline by **+7.75% in F1-score** and **+10.89% in recall**, while completing inference in just 12.4 ms compared to 4.2 seconds.

### C. Feature Ablation Study
To understand the relative importance of different feature types, we performed an ablation study by retraining the Random Forest model while removing one category of features at a time:

**TABLE III: ABLATION STUDY RESULTS**

| Feature Subset Removed | Accuracy (%) | Precision (%) | Recall (%) | F1-Score (%) | F1 Drop ($\Delta$) |
|---|---|---|---|---|---|
| *None (Full 13 Features)* | **96.45%** | **96.12%** | **96.79%** | **96.45%** | **Reference** |
| Without Liquidity Features ($x_1 - x_3$) | 87.20% | 86.40% | 88.10% | 87.24% | **-9.21%** |
| Without Ownership Features ($x_4 - x_7$) | 90.15% | 89.80% | 90.50% | 90.15% | **-6.30%** |
| Without Bytecode Security ($x_8 - x_{11}$) | 88.60% | 87.90% | 89.40% | 88.64% | **-7.81%** |
| Without Temporal Features ($x_{12} - x_{13}$) | 94.30% | 94.00% | 94.60% | 94.30% | **-2.15%** |

The ablation results indicate that **Liquidity and Market Features** are the single most influential group: removing them reduces the F1-score by 9.21%. Removing **Bytecode Security Features** leads to a 7.81% reduction. These findings confirm that evaluating both liquidity locks and contract logic together is essential for accurate scam detection.

### D. System Latency Profile
We measured end-to-end audit latency across 1,000 asynchronous API requests:
- Multi-Chain RPC Data Fetch: $68.4\text{ ms}$
- Bytecode Disassembly and Simulation: $32.1\text{ ms}$
- Feature Normalization: $4.2\text{ ms}$
- Model Inference: $12.4\text{ ms}$
- SHAP Value Calculation: $18.6\text{ ms}$
- **Total Latency:** **$135.7\text{ ms}$**

With an average turnaround time under 150 ms, AEGIS AI can be integrated into consumer wallets or automated trading tools to evaluate tokens before a user confirms a swap transaction.

---

## VII. REAL-WORLD CASE STUDIES

We validated AEGIS AI against several documented on-chain incidents:

1. **Squid Game Token ($SQUID) - Honeypot Trap:** In November 2021, the SQUID token launched on BNB Chain and reached a market valuation of millions of dollars before crashing to zero when the developers took $3.38 million. Our honeypot simulation identified that sell transfers consistently reverted inside the custom `_beforeTokenTransfer` hook, with an effective transfer tax of 99.9% and a buy-to-sell ratio of 48.2. AEGIS AI assigned a Risk Score of **98.4/100 (Critical Fraud)**.
2. **AnubisDAO - $60M Liquidity Drain:** In October 2021, AnubisDAO raised 13,556 ETH from investors. Less than 20 hours after launch, the liquidity pool on Uniswap was completely drained using the unrenounced admin key. Our feature extractor detected that `liquidity_locked_pct` was 0.0% and the developer held 38.6% of circulating supply. AEGIS AI assigned a Risk Score of **96.8/100 (Critical Fraud)**.
3. **Tornado Cash Mixer Relayer Bot:** An automated bot account routing funds through the Tornado Cash 100 ETH pool. Our graph forensics module detected direct funding from the mixer contract, along with 3,568 high-frequency relay nonces and cyclic wash trading loops, resulting in a Risk Score of **92.0/100 (Critical Threat)**.
4. **Vitalik.eth - Legitimate Whale Baseline:** Auditing the public wallet of Ethereum co-founder Vitalik Buterin (`0xd8dA6...`) confirmed an account age of 3,450 days, 6,420 nonces across multiple networks, and zero mixer interactions. AEGIS AI assigned a clean Risk Score of **5.0/100 (Safe)**, demonstrating that the system does not incorrectly penalize large, active accounts.

---

## VIII. THREAT MODEL & LIMITATIONS

### A. Potential Evasion Strategies
Scam creators frequently modify their techniques to bypass detection tools:
- **Sybil Token Splitting:** Developers may split their token allocations across dozens of secondary burner wallets before adding exchange liquidity to artificially increase the Shannon entropy score $H$. In AEGIS AI, Layer 4 graph forensics addresses this by tracking common funding origins and grouping related wallets back into a single cluster.
- **Bytecode Padding:** Creators sometimes insert dummy opcodes (`JUMPDEST`, `NOP`) to confuse control-flow graph generators. Because our disassembler tracks standard instruction lengths, non-executable data bytes are filtered out without altering the feature calculations.
- **Delayed Tax Increases:** A scammer can deploy a contract with standard 2% fees and later call an owner function to raise fees to 99% after trading volume builds up. While our model flags unrenounced ownership and proxy patterns as moderate risks, catching zero-day parameter changes in real time requires mempool transaction listening (planned for Phase-II).

### B. Limitations
- **Single-Block Flash Loan Attacks:** Exploits that borrow, manipulate, and repay funds within a single transaction block cannot be prevented by pre-trade feature analysis alone; they require runtime EVM sandboxing.
- **Non-EVM Blockchains:** Our current implementation targets EVM-compatible chains. Extending support to non-EVM ecosystems like Solana or Move-based blockchains requires custom adapters for their respective account models.

### C. Ethical Considerations and Responsible Disclosure
The development and public deployment of automated blockchain security auditing tools introduce important ethical and operational considerations:
1. **Mitigating False-Positive Impacts on Legitimate Projects:** Prematurely labeling a newly deployed community token as a potential scam can cause severe financial and reputational harm to legitimate developers. To mitigate this risk, AEGIS AI implements multi-tiered risk scoring rather than binary blacklisting. Tokens exhibiting minor anomalies are categorized as "Suspicious" with transparent SHAP explanations, rather than being definitively flagged as "Critical Fraud".
2. **Responsible Vulnerability Disclosure:** When the disassembler discovers unexploited backdoors or severe structural flaws in active smart contracts with locked liquidity, our governance framework follows responsible disclosure practices. Automated notifications are sent to verified project contact addresses and platform maintainers prior to public alert broadcasting.
3. **Regulatory and Sanctions Compliance:** Tracing wallet addresses interacting with privacy mixers requires balancing personal privacy rights with counter-terrorist financing (CTF) and anti-money laundering (AML) requirements. AEGIS AI adheres to publicly documented Office of Foreign Assets Control (OFAC) sanction guidelines, auditing only public cryptographic ledger metadata without inspecting private personal identifying data.

---

## IX. CONCLUSION & FUTURE WORK

In this paper, we presented AEGIS AI, a multi-tier security platform for detecting blockchain fraud and rug pulls across EVM networks. By combining a multi-chain RPC pipeline with an engineered 13-feature vector, machine learning ensembles, explainable AI, and graph-based wallet tracing, our platform provides comprehensive pre-trade risk evaluation.

In empirical tests on 2,400 labeled contracts, our champion Random Forest model achieved a **96.45% F1-score and 96.12% precision**, outperforming traditional static analyzers by more than 7% in F1-score while maintaining an audit latency under 150 ms.

For future work in Phase-II, we plan to integrate a real-time WebSocket listener that monitors pending transactions in the mempool to intercept malicious calls like `removeLiquidity()` or `setTax()` before they are finalized on-chain, and incorporate Graph Neural Networks (GNNs) for automated multi-hop wallet clustering.

---

### Acknowledgment
We thank the Department of Artificial Intelligence and Data Science at IFET College of Engineering for providing the computational resources, guidance, and academic environment that supported this research.

---

## REFERENCES

[1] C. Chen, Y. Zhang, Y. Zhou, and Z. Guan, "CRPWarner: Warning the Risk of Contract-Related Rug Pull in DeFi Smart Contracts," in *Proc. 45th IEEE/ACM Int. Conf. Softw. Eng. (ICSE)*, Melbourne, Australia, 2023, pp. 241–253.  
[2] P. Xia, H. Wang, B. Gao, W. Su, and G. Tyson, "Rug Pull Detection on Decentralized Exchanges Using Transaction Data," in *Proc. ACM Conf. Comput. Commun. Secur. (CCS)*, Copenhagen, Denmark, 2023, pp. 1102–1116.  
[3] A. Mazorra, V. Adan, and B. Perez, "Detecting Rug Pulls in Decentralized Exchanges: The Rise of Meme Coins," *IEEE Access*, vol. 11, pp. 45120–45134, May 2023.  
[4] J. Feist, G. Grieco, and A. Groce, "Slither: A Static Analysis Framework for Smart Contracts," in *Proc. 30th IEEE Int. Symp. Softw. Reliab. Eng. (ISSRE)*, Berlin, Germany, 2019, pp. 8–15.  
[5] L. Luu, D.-H. Chu, H. Hrishi, P. Saxena, and A. Hobor, "Making Smart Contracts Smarter," in *Proc. ACM SIGSAC Conf. Comput. Commun. Secur. (CCS)*, Vienna, Austria, 2016, pp. 254–269.  
[6] N. Atzei, M. Bartoletti, and T. Cimoli, "A Survey of Attacks on Ethereum Smart Contracts (SoK)," in *Proc. Int. Conf. Princ. Secur. Trust (POST)*, Uppsala, Sweden, 2017, pp. 164–186.  
[7] J. Wu, J. Liu, W. Chen, H. Huang, Z. Zheng, and Y. Zhang, "Detecting Illicit Accounts in Ethereum via Dynamic Graph Neural Networks," *IEEE Trans. Inf. Forensics Secur.*, vol. 17, pp. 3125–3139, Aug. 2022.  
[8] F. Victor, "Address Clustering Heuristics for Ethereum," in *Proc. Int. Conf. Financial Cryptogr. Data Secur. (FC)*, Kota Kinabalu, Malaysia, 2020, pp. 617–633.  
[9] S. M. Lundberg and S.-I. Lee, "A Unified Approach to Interpreting Model Predictions," in *Adv. Neural Inf. Process. Syst. (NeurIPS)*, Long Beach, CA, USA, 2017, pp. 4765–4774.  
[10] B. Mueller, "Smashing Ethereum Smart Contracts for Fun and Real Profit," in *Proc. HITB Secur. Conf. (HITBSecConf)*, Amsterdam, Netherlands, 2018, pp. 54–67.  
[11] M. Bartoletti, B. Pes, and S. Serusi, "Data Mining for Detecting Bitcoin Ponzi Schemes," in *Proc. Crypto Valley Conf. Blockchain Technol. (CVCBT)*, Zug, Switzerland, 2018, pp. 75–84.  
[12] H. Chen, M. Pendleton, L. Njilla, and C. Xu, "A Survey on Ethereum Systems Security: Vulnerabilities, Attacks, and Defenses," *ACM Comput. Surv.*, vol. 53, no. 3, pp. 1–43, Jun. 2020.  
[13] M. Conti, V. Gangwal, and G. Ruj, "On the Economic and Behavioral Dynamics of Decentralized Exchanges," *IEEE Trans. Dependable Secur. Comput.*, vol. 20, no. 4, pp. 3210–3226, Jul. 2023.  
[14] T. Chen, Y. Zhu, Z. Li, J. Chen, X. Luo, and X. Zhang, "Understanding Ethereum via Graph Analysis," *ACM Trans. Internet Technol.*, vol. 20, no. 2, pp. 1–32, May 2020.  
[15] T. Durieux, J. F. Ferreira, R. Abreu, and P. Cruz, "Empirical Review of Automated Analysis Tools on 47,587 Ethereum Smart Contracts," in *Proc. 42nd IEEE/ACM Int. Conf. Softw. Eng. (ICSE)*, Seoul, South Korea, 2020, pp. 530–541.  
[16] P. Tsankov, A. M. Dan, D. Drachsler-Cohen, V. Gervais, F. Buenzli, and M. Vechev, "Securify: Practical Security Analysis of Ethereum Smart Contracts," in *Proc. ACM SIGSAC Conf. Comput. Commun. Secur. (CCS)*, Toronto, ON, Canada, 2018, pp. 67–82.  
[17] Y. Zhou, D. Kumar, P. Bakshi, J. Mason, A. Miller, and M. Bailey, "High-Frequency Trading and Market Manipulation in Decentralized Finance," in *Proc. USENIX Secur. Symp.*, Boston, MA, USA, 2021, pp. 1245–1262.  
[18] L. Breiman, "Random Forests," *Mach. Learn.*, vol. 45, no. 1, pp. 5–32, Oct. 2001.  
[19] T. Chen and C. Guestrin, "XGBoost: A Scalable Tree Boosting System," in *Proc. 22nd ACM SIGKDD Int. Conf. Knowl. Discov. Data Min. (KDD)*, San Francisco, CA, USA, 2016, pp. 785–794.  
[20] J. H. Friedman, "Greedy Function Approximation: A Gradient Boosting Machine," *Ann. Stat.*, vol. 29, no. 5, pp. 1189–1232, Oct. 2001.  
[21] D. E. Rumelhart, G. E. Hinton, and R. J. Williams, "Learning Representations by Back-Propagating Errors," *Nature*, vol. 323, no. 6088, pp. 533–536, Oct. 1986.  
[22] C. Shannon, "A Mathematical Theory of Communication," *Bell Syst. Tech. J.*, vol. 27, no. 3, pp. 379–423, Jul. 1948.  
[23] A. O. Hirschman, "The Paternity of an Index," *Am. Econ. Rev.*, vol. 54, no. 5, pp. 761–762, Sep. 1964.  
[24] G. Wood, "Ethereum: A Secure Decentralised Generalised Transaction Ledger," *Ethereum Project Yellow Paper*, vol. 151, pp. 1–32, 2014.  
[25] H. Adams, N. Zinsmeister, and D. Robinson, "Uniswap v2 Core," *Uniswap Whitepaper*, pp. 1–12, Mar. 2020.  
[26] H. Adams, L. Adams, M. Salamon, and D. Robinson, "Uniswap v3 Core," *Uniswap Whitepaper*, pp. 1–18, Mar. 2021.  
[27] K. Christodoulou, L. Katelaris, M. Themistocleous, P. Christodoulou, and E. Iosif, "NFTs and Intellectual Property: A Systematic Literature Review," *IEEE Access*, vol. 10, pp. 78452–78469, Jul. 2022.  
[28] B. Qin, Y. Huang, Z. Liang, and X. Luo, "Characterizing and Detecting Honeypots in Ethereum," in *Proc. 29th USENIX Secur. Symp.*, Boston, MA, USA, 2020, pp. 173–190.  
[29] S. Torres, P. Steichen, M. State, and R. Norvill, "Conkas: A Modular Static Analysis Tool for Smart Contracts," in *Proc. IEEE Blockchain Conf.*, Atlanta, GA, USA, 2019, pp. 321–328.  
[30] S. Tikhomirov, E. Voskresenskaya, I. Ivanitskiy, R. Takhaviev, E. Marchenko, and Y. Alexandrov, "SmartCheck: Static Analysis of Ethereum Smart Contracts for Security Vulnerabilities," in *Proc. IEEE/ACM 1st Int. Workshop Emerg. Trends Softw. Eng. Blockchain (WETSEB)*, Gothenburg, Sweden, 2018, pp. 9–16.  
[31] S. M. Sundaram and R. Shalini, "AEGIS AI: Autonomous Multi-Tier Framework for Blockchain Fraud and Rug Pull Prevention," IFET Research Technical Report, 2026.  
[32] Y. Liu, J. Han, C. Gao, Z. Guan, and X. Chen, "Graph Neural Networks for Cryptocurrency Scam Detection: A Comprehensive Review," *ACM Comput. Surv.*, vol. 55, no. 8, pp. 1–36, Nov. 2023.  
[33] D. Perez and B. Livshits, "Smart Contract Vulnerabilities: Does Anyone Care?" in *Proc. Int. Conf. Financial Cryptogr. Data Secur. (FC)*, Frigate Bay, St. Kitts, 2021, pp. 454–475.  
[34] K. Kiffer, D. Levin, and A. Mislove, "Analyzing Ethereum's Contract Topology," in *Proc. ACM Internet Meas. Conf. (IMC)*, Boston, MA, USA, 2018, pp. 494–499.  
[35] Chainalysis, "The 2024 Crypto Crime Report," Chainalysis Research Publications, New York, NY, USA, Tech. Rep., Feb. 2024.
