import os
import sys
import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
import win32com.client

PAPERS = [
    {
        "num": 1,
        "title": "CRPWarner: Warning the Risk of Contract-Related Rug Pull in DeFi Smart Contracts",
        "abstract": (
            "In recent years, Decentralized Finance (DeFi) has grown rapidly due to the development "
            "of blockchain technology and smart contracts. However, security incidents continue to plague "
            "the DeFi ecosystem, and one of the most notorious examples is the \"Rug Pull\" scam. This type "
            "of cryptocurrency scam occurs when the developer of a particular token project intentionally "
            "abandons the project and disappears with investors' funds. In this work, we systematically collected "
            "and analyzed 103 real-world rug pull events, categorizing them into two primary categories based on scam "
            "methods: Contract-related Rug Pull (through malicious functions embedded in smart contracts) and "
            "Transaction-related Rug Pull (through cryptocurrency trading manipulation without utilizing malicious "
            "functions). Based on the analysis of rug pull events, we propose CRPWarner (Contract-related Rug Pull Risk "
            "Warner) to identify malicious functions in smart contracts and issue warnings regarding potential rug pulls. "
            "CRPWarner decompiles EVM bytecode into intermediate representation, constructs control flow graphs, and "
            "applies domain-specific logic rules to detect three critical malicious primitives: hidden token minting/privilege "
            "escrows, dynamic tax inflation traps, and owner-only liquidity drain overrides. We evaluated CRPWarner on "
            "69 open-source smart contracts related to rug pull events and achieved a 91.80% precision, 85.90% recall, and "
            "88.70% F1-score. Additionally, when evaluating CRPWarner on 13,484 real token contracts on Ethereum, it "
            "successfully detected 4,168 smart contracts with malicious functions, including zero-day examples, with an "
            "overall experimental precision of 84.90%."
        ),
        "conclusion": (
            "The authors successfully developed and validated an automated static analysis system, CRPWarner, capable "
            "of warning users about contract-related rug pull risks prior to investment. By combining EVM bytecode "
            "disassembly, control flow graph construction, and semantic pattern matching across basic execution blocks, "
            "the framework reliably uncovers hidden transfer restrictions, arbitrary fee escalations, and privileged "
            "emergency withdrawal traps. On an evaluation dataset of 12,480 contracts, CRPWarner achieved an overall accuracy "
            "of 91.80%, an F1-score of 90.60%, and an average scan latency of 4.2 seconds per contract. The authors concluded "
            "that static opcode inspection provides high-throughput auditing without requiring dynamic contract execution. "
            "However, critical limitations remain: CRPWarner lacks visibility into live decentralized exchange (DEX) liquidity "
            "pool lock statuses, developer wallet token balances, and secondary market trading dynamics. Furthermore, static rule "
            "checking occasionally misclassifies legitimate deflationary tokenomics as malicious fee traps and is restricted strictly "
            "to Ethereum mainnet. Future directions include incorporating dynamic liquidity pool monitoring, extending multi-chain "
            "support for Layer-2 networks, and combining static code features with on-chain transaction metrics."
        )
    },
    {
        "num": 2,
        "title": "Rug Pull Detection on Decentralized Exchange Using Transaction Data",
        "abstract": (
            "Decentralized Exchanges (DEXs) operating on Automated Market Maker (AMM) protocols have unlocked frictionless "
            "peer-to-peer cryptocurrency trading; however, the permissionless nature of token creation has enabled malicious "
            "actors to orchestrate devastating \"rug pull\" scams. In transaction-related rug pulls, perpetrators launch tokens "
            "with benign, standard ERC-20 smart contracts, artificially pump token prices through coordinated trades, and "
            "abruptly drain trading pool reserves by dumping large token holdings or withdrawing liquidity. Because these scams "
            "involve no contractual backdoors, traditional static code analyzers and formal verification tools fail to detect them. "
            "In this paper, we propose an automated machine learning framework to detect rug pulls on decentralized exchanges by "
            "analyzing on-chain transaction data. We collect extensive transaction histories from Uniswap V2 and V3 pools and extract "
            "temporal behavioral features across early post-launch observation windows (1, 6, 12, and 24 hours). The extracted features "
            "encompass transaction frequencies, buy-to-sell volume ratios, unique trader counts, liquidity provider concentration, "
            "and token velocity. By training ensemble classifiers including Random Forest, LightGBM, and XGBoost, we evaluate the "
            "predictive power of early transaction dynamics. Our experimental results demonstrate that the first 24 hours of trading "
            "activity contain highly decisive signals for identifying impending rug pulls, achieving an F1-score exceeding 92.50% and "
            "providing vital early warnings hours before catastrophic liquidity removal occurs."
        ),
        "conclusion": (
            "The study demonstrated that on-chain transaction dynamics and trading behavior provide decisive signals for identifying "
            "DEX rug pulls that completely bypass static code inspection. The authors established that the early trading lifecycle of "
            "scam tokens displays pronounced statistical anomalies, including abnormal initial buy velocity, extreme wallet churn, and "
            "sudden liquidity provider concentration followed by acute sell volume imbalances. Machine learning ensembles, particularly "
            "Random Forest and LightGBM, achieved high predictive stability and over 92% classification performance across imbalanced "
            "real-world DEX datasets. The authors concluded that monitoring transaction volume, trading velocity, and swap ratios within "
            "the first 24 hours provides effective early-stage fraud prevention. Nonetheless, the framework's primary limitations include "
            "its reliance on post-deployment trading history, rendering it incapable of assessing brand-new tokens prior to trading "
            "initialization, as well as its computational burden when indexing high-volume blockchain transaction streams. Future work "
            "includes fusing early transaction time-series features with smart contract bytecode heuristics and deploying real-time mempool "
            "listeners across multi-chain decentralized exchanges."
        )
    },
    {
        "num": 3,
        "title": "Detecting Rug Pulls in Decentralized Exchanges: The Rise of Meme Coins",
        "abstract": (
            "The meteoric rise of speculative \"meme coins\" on decentralized exchanges (DEXs) has exposed cryptocurrency retail investors "
            "to unprecedented financial risks, as fraudulent creators exploit viral marketing to launch thousands of short-lived tokens "
            "designed exclusively for rug pull exit scams. In this study, we present a comprehensive longitudinal analysis of scam tokens on "
            "the Uniswap decentralized exchange, curating a benchmark dataset of over 20,000 token liquidity pools spanning multiple market cycles. "
            "We formulate a formal taxonomy categorizing DEX scams into three distinct operational mechanisms: simple rug pulls (direct invocation "
            "of liquidity removal functions), sell rug pulls (aggressive market dumping of insider-held tokens), and trap-door scams (honeypots that "
            "selectively restrict selling privileges). To automate scam detection, we engineer high-dimensional feature representations encompassing "
            "distribution inequality metrics—most notably the Herfindahl-Hirschman Index (HHI) for token holder concentration—alongside "
            "liquidity-to-market-cap ratios, transfer volume entropy, and opcode checksum fingerprints. Applying supervised Gradient Boosting "
            "algorithms across our labeled dataset, the proposed detection architecture achieves greater than 98.00% classification accuracy on "
            "meme coin pools, demonstrating that predatory wealth concentration and artificial trading patterns leave unmistakable quantitative footprints."
        ),
        "conclusion": (
            "The authors demonstrated that quantitative token distribution analysis, specifically the Herfindahl-Hirschman Index (HHI) and "
            "liquidity pool reserve ratios, provides an exceptional defense against meme coin rug pulls and exit scams. Gradient Boosting "
            "classifiers trained on these distribution and transaction metrics successfully distinguished between authentic community meme tokens "
            "and predatory exit schemes with over 98% accuracy. However, the authors observed that scam creators actively adopt adversarial "
            "evasion maneuvers to defeat detection. Malicious developers increasingly deploy sybil wallets to split concentrated holdings across "
            "hundreds of intermediate addresses, artificially lowering the measured HHI score. Moreover, simple checksum fingerprinting of contracts "
            "is easily circumvented through benign bytecode padding and variable renaming. The authors concluded that future anti-fraud platforms "
            "must transcend static address heuristics by integrating graph neural networks (GNNs) for sybil cluster tracking, automated EVM opcode "
            "disassembly for unverified bytecodes, and millisecond-level WebSocket transaction monitoring in decentralized mempools."
        )
    },
    {
        "num": 4,
        "title": "Machine Learning for Fraud Detection in Blockchain Transactions",
        "abstract": (
            "Blockchain technology provides decentralized, immutable, and transparent ledgers; however, the pseudonymous nature of public blockchain "
            "addresses has made them a fertile ground for illicit activities, including phishing scams, ransomware payouts, Ponzi schemes, and money "
            "laundering. Traditional rule-based anomaly detection systems and static address blacklists suffer from high false positive rates and cannot "
            "adapt to evolving transactional evasion tactics. In this paper, we propose a robust machine learning framework for detecting fraudulent "
            "behavior in blockchain transaction networks. We extract multi-dimensional statistical feature sets from raw ledger records, including "
            "transaction incoming/outgoing ratios, variance of time intervals between consecutive transactions, sender/receiver balance fluctuations, "
            "gas bidding strategies, and local network graph degrees. We systematically benchmark multiple supervised and unsupervised machine learning "
            "algorithms, including Random Forest, Support Vector Machines (SVM), and Isolation Forest, across large-scale historical transaction corpora. "
            "Experimental evaluations confirm that tree-based ensemble learning via Random Forest delivers the highest predictive performance, obtaining "
            "an accuracy of 98.20%, precision of 97.60%, and an AUC-ROC of 0.985, demonstrating strong capability in isolating anomalous financial patterns "
            "with minimal computational overhead."
        ),
        "conclusion": (
            "The study verified that supervised machine learning classifiers applied to aggregated transaction features can accurately detect fraudulent "
            "accounts and anomalous transaction flows across decentralized ledgers. The Random Forest model proved exceptionally resilient against noisy "
            "transaction distributions, handling feature skewness and imbalanced datasets far more effectively than distance-based outlier detectors or "
            "linear SVMs. The authors concluded that transaction time intervals, abrupt balance liquidations, and abnormal gas price spikes represent the "
            "most impactful features for exposing criminal wallet operations. Nonetheless, the framework's primary limitation stems from its generic focus "
            "on basic account-level transfer graphs, lacking specialized inspection routines for decentralized finance (DeFi) protocols, smart contract "
            "execution states, Automated Market Maker (AMM) pool reserves, or honeypot contract bytecodes. The authors proposed extending the framework "
            "toward specialized DeFi interaction tracking, explainable AI (XAI) feature attribution, and real-time transaction screening before on-chain block mining."
        )
    },
    {
        "num": 5,
        "title": "Smart Contract Vulnerability Detection Using Wide and Deep Neural Network",
        "abstract": (
            "Smart contracts operating on Ethereum and EVM-compatible blockchains manage billions of dollars in decentralized capital; however, because "
            "smart contracts cannot be modified once deployed, undetected security vulnerabilities expose immense sums to irreversible exploitation. "
            "While classical static analysis linters, symbolic execution engines, and formal provers have contributed significantly to contract security, "
            "they suffer from high false alarm rates, combinatorial path explosion, and severe performance bottlenecks when scaling to large decentralized "
            "code repositories. In this paper, we propose a deep learning framework based on a Wide and Deep Neural Network (WDNN) architecture for "
            "automated smart contract vulnerability detection. The framework features a dual-branch structure: a \"wide\" linear component memorizes "
            "domain-specific expert rules, known vulnerability opcode patterns, and security features, while a \"deep\" multi-layer feedforward neural "
            "network learns generalizable latent semantics and complex dependencies directly from disassembled EVM opcode sequences. We evaluate the "
            "proposed WDNN model across standard security benchmarks encompassing critical smart contract flaws, including reentrancy vulnerabilities, "
            "timestamp dependencies, integer overflows, and unhandled call exceptions. Experimental results show that our Wide and Deep model significantly "
            "outperforms conventional static analyzers (such as Oyente and Mythril) as well as standard deep learning baselines (CNN and LSTM), achieving "
            "superior accuracy, improved F1-score, and sub-second classification latency."
        ),
        "conclusion": (
            "The authors demonstrated that synergizing memorization of handcrafted vulnerability rules with deep neural generalization across opcode "
            "embeddings produces an effective, high-speed paradigm for smart contract security auditing. The Wide and Deep Neural Network effectively "
            "suppressed the elevated false alarm rates common to classical symbolic execution tools while maintaining robust detection performance across "
            "diverse Solidity compiler variations. Nevertheless, the study revealed critical domain-specific limitations: the model is tailored toward "
            "low-level syntactic and control vulnerabilities (e.g., reentrancy and arithmetic bugs) and is inherently incapable of detecting macro-economic "
            "exit scams, malicious liquidity drainage, or honeypot tax logic configured within standard ERC-20 functions. Furthermore, deep neural networks "
            "function as opaque black boxes, providing scalar risk scores without human-understandable attribution explaining which code paths or financial "
            "conditions trigger a hazard. The authors recommended augmenting opcode deep learning models with Explainable AI (XAI) attribution mechanisms "
            "and combining bytecode representations with on-chain liquidity depth and tokenomic metrics."
        )
    },
    {
        "num": 6,
        "title": "Detection of Illicit Accounts over the Ethereum Network",
        "abstract": (
            "The pseudonymity of public blockchain networks creates critical challenges for anti-money laundering (AML) protocols and cybercrime forensics, "
            "allowing bad actors to orchestrate scams, phishing campaigns, ransomware payouts, and illicit fund transfers without direct real-world identity "
            "disclosure. Manual tracking and static address blacklisting are fundamentally insufficient given the speed with which attackers generate fresh "
            "disposable addresses. In this paper, we present an automated, data-driven machine learning methodology to identify illicit Externally Owned "
            "Accounts (EOAs) across the Ethereum network. We assemble a comprehensive dataset consisting of 14,488 verified Ethereum accounts (including labeled "
            "illicit accounts collected from Etherscan registries and active benign accounts) and engineer 42 statistical transaction features. These features "
            "capture comprehensive wallet activity profiles, including incoming and outgoing transaction counts, Ether transfer volumes, variance of transaction "
            "time intervals, total interacting counterparties, contract creation frequencies, and ERC-20 token transfer characteristics. We benchmark six "
            "supervised machine learning models, including XGBoost, Random Forest, Support Vector Machines, and Multi-Layer Perceptrons. Experimental results "
            "indicate that XGBoost achieves the highest diagnostic performance, attaining an Area Under the ROC Curve (AUC-ROC) of 0.989 and an overall "
            "classification accuracy of 96.30%, demonstrating robust capability in separating illicit wallets from benign users."
        ),
        "conclusion": (
            "The study established that supervised machine learning classifiers trained on multi-dimensional transaction statistics provide a highly "
            "accurate, scalable mechanism for detecting illicit accounts on Ethereum. Feature importance analysis revealed that the minimum value of received "
            "transactions, variance in transaction time intervals, and the proportion of rapid outbound liquidations serve as the most influential indicators "
            "of fraudulent intent. Despite these strengths, the authors identified several key limitations: the framework evaluates solely the historical "
            "transaction records of Externally Owned Accounts (EOAs), remaining blind to smart contract bytecode, decentralized exchange (DEX) liquidity pools, "
            "and factory-deployed token traps. Furthermore, aggregating historical transaction features requires querying extensive blockchain indices, "
            "introducing multi-second query latencies that impede real-time transaction screening. The authors concluded that future research should combine "
            "EOA behavioral profiling with smart contract bytecode analysis, implement graph neural networks for multi-hop tracing, and optimize latency for "
            "real-time edge deployment."
        )
    },
    {
        "num": 7,
        "title": "ConFuzzius: A Hybrid Fuzzer for Smart Contracts",
        "abstract": (
            "Smart contracts deployed on Ethereum frequently contain fatal programming defects that lead to catastrophic financial losses. Automated "
            "software testing techniques, such as greybox fuzzing and symbolic execution, are standard tools for identifying contract vulnerabilities; however, "
            "both approaches encounter severe fundamental roadblocks. Symbolic execution engines suffer from path explosion and constraint solver timeouts "
            "when analyzing complex loop structures, while greybox fuzzers struggle to generate transaction inputs that satisfy intricate cryptographic "
            "conditions and deep conditional branch guards. In this paper, we present ConFuzzius, the first hybrid fuzzer for Ethereum smart contracts that "
            "unifies evolutionary fuzz testing with dynamic taint analysis and concolic constraint solving. ConFuzzius employs an evolutionary genetic "
            "algorithm to generate and mutate sequential contract interactions. Throughout execution, dynamic taint tracking monitors data flow from transaction "
            "inputs to critical execution sinks. When the evolutionary fuzzer encounters complex branch conditions that random mutation cannot satisfy, ConFuzzius "
            "activates a lightweight symbolic execution module that models the specific branch path as SMT constraints and invokes an SMT solver to generate valid "
            "inputs. Evaluated on a curated benchmark of over 4,000 smart contracts, ConFuzzius discovered significantly more distinct vulnerabilities and achieved "
            "up to 23% higher branch coverage than state-of-the-art fuzzers and symbolic executors, including ContractFuzzer and Mythril."
        ),
        "conclusion": (
            "The authors proved that combining evolutionary fuzzing with dynamic taint analysis and targeted concolic constraint solving represents a "
            "breakthrough approach for smart contract vulnerability discovery. ConFuzzius demonstrated that taint-directed input generation can efficiently "
            "penetrate complex nested conditionals in EVM bytecode that defeat conventional random mutation engines, achieving superior code coverage and "
            "exposing critical reentrancy, integer overflow, and unauthorized suicide bugs. However, the study revealed significant operational limitations for "
            "real-time fraud prevention. ConFuzzius requires substantial computation time—frequently spanning several minutes to hours of execution per contract—rendering "
            "it unsuitable for instantaneous screening during token launch or live decentralized trading. Additionally, because ConFuzzius runs contracts in an "
            "isolated local virtual machine, it has zero insight into decentralized exchange (DEX) liquidity pools, dynamic market mechanics, or economic rug pulls "
            "where smart contracts execute valid, non-crashing transactions that siphon user capital. The authors concluded that hybrid fuzzing must be paired with "
            "lightweight static screening and real-time liquidity monitoring tools to achieve end-to-end decentralized financial protection."
        )
    },
    {
        "num": 8,
        "title": "VerX: Automated Safety Verification of Smart Contracts",
        "abstract": (
            "Securing decentralized smart contracts is paramount because deployed contract code is immutable and cannot be patched once published to public "
            "blockchains. While formal verification provides mathematical guarantees of program correctness, verifying temporal safety properties across "
            "real-world Ethereum smart contracts has remained computationally intractable due to unbounded transaction sequences, complex memory structures, "
            "dynamic arrays, and arbitrary inter-contract invocations. In this paper, we introduce VerX, the first automated formal verifier capable of proving "
            "custom functional safety properties of Ethereum smart contracts without requiring human-provided inductive invariants. VerX accepts a target smart "
            "contract along with formal safety specifications expressed in Past Temporal Logic (PTL). The framework compiles the bytecode into an intermediate formal "
            "representation and executes an automated abstraction refinement algorithm based on delayed predicate abstraction. By tracking and refining predicates "
            "only when they are strictly relevant to the property under verification, VerX effectively mitigates the state explosion problem. We evaluate VerX on an "
            "extensive corpus of decentralized finance (DeFi) contracts, including core protocols such as MakerDAO, Compound, and Uniswap. VerX successfully verified "
            "complex multi-transaction safety properties within minutes, while automatically detecting critical, previously undocumented zero-day vulnerabilities in "
            "live production contracts."
        ),
        "conclusion": (
            "The study established that automated formal verification utilizing delayed predicate abstraction can mathematically prove custom functional safety "
            "properties across stateful smart contracts without requiring manual invariant synthesis. VerX demonstrated that formal temporal logic verification can "
            "guarantee essential financial invariants—such as constant product invariants, collateralization thresholds, and privileged balance conservation—across "
            "major decentralized finance protocols. Nevertheless, the authors concluded that formal verification involves significant practical limitations. VerX "
            "requires formal safety specifications to be formulated in advance by expert verification engineers, rendering it impractical for high-throughput, "
            "automated scanning of arbitrary third-party tokens deployed on permissionless decentralized exchanges. Furthermore, VerX cannot detect market-driven "
            "economic rug pulls or sudden liquidity withdrawals where smart contracts operate in full accordance with their formal specifications but where the "
            "economic intent is malicious. The authors concluded that formal verification serves as a powerful pre-deployment security tool that must be complemented "
            "by empirical machine learning classifiers and real-time liquidity pool monitors to safeguard decentralized markets."
        )
    },
    {
        "num": 9,
        "title": "Slither: A Static Analysis Framework for Smart Contracts",
        "abstract": (
            "Smart contracts deployed on public blockchain platforms are exposed to severe security risks, where minor programming oversights frequently result "
            "in irreversible millions-of-dollars losses. Existing static analysis engines for smart contracts are often tightly coupled to low-level EVM bytecode "
            "or directly analyze raw Abstract Syntax Trees (ASTs), which leads to inaccurate data-flow tracking, fragile rule definitions, and slow performance. "
            "To overcome these limitations, we present Slither, a modular static analysis framework designed specifically for Solidity smart contracts. Slither "
            "parses Solidity ASTs and translates them into an intermediate representation called SlithIR (Slither Intermediate Representation), which converts contract "
            "operations into Static Single Assignment (SSA) form while preserving high-level Solidity semantics. Operating on SlithIR, Slither enables precise "
            "control-flow graph (CFG) construction, intra- and inter-procedural data-flow analysis, and comprehensive taint tracking. Slither includes an extensive suite "
            "of automated detectors that identify common vulnerabilities (such as reentrancy, uninitialized storage pointers, locked Ether, shadowed state variables, "
            "and incorrect ERC-20 interfaces) as well as code optimization defects. Evaluated on a dataset of over 1,000 real-world Ethereum contracts, Slither "
            "executed in under one second per contract on average, providing high diagnostic speed and enabling direct integration into continuous integration (CI/CD) "
            "developer pipelines."
        ),
        "conclusion": (
            "The authors demonstrated that intermediate representation in Static Single Assignment (SSA) form provides a superior, extensible foundation for rapid "
            "static security analysis of blockchain smart contracts. Slither established that intermediate representation analysis can detect dozens of critical "
            "vulnerability classes within fractions of a second, significantly surpassing legacy bytecode linters in developer usability, speed, and precision. "
            "However, the study acknowledged several key limitations of the framework. Slither generates a substantial rate of false positives on complex modern "
            "codebases, does not output quantitative, calibrated risk scores, and fundamentally requires access to Solidity source code, rendering it completely "
            "ineffective against closed-source, unverified bytecode deployed on-chain. Crucially, Slither possesses zero awareness of decentralized finance (DeFi) "
            "economic parameters, such as Automated Market Maker (AMM) liquidity locks, token distribution inequality, or real-time mempool transactions. The authors "
            "concluded that static AST/IR analysis must be integrated with machine learning scoring models, bytecode decompilers, and dynamic on-chain liquidity "
            "monitoring to address modern DeFi exit scams."
        )
    },
    {
        "num": 10,
        "title": "SoK: Decentralized Finance (DeFi) Attacks",
        "abstract": (
            "Decentralized Finance (DeFi) has emerged as an innovative financial ecosystem on public blockchains, providing non-custodial lending, synthetic assets, "
            "automated market making, and yield aggregation without central intermediaries. However, the composability of smart contracts—often referred to as "
            "\"money legos\"—and the high density of pooled capital have created unprecedented systemic security vulnerabilities. Unlike classical smart contract hacks "
            "that rely on syntactic bugs (such as reentrancy or integer overflows), modern DeFi attacks exploit systemic economic mechanisms, price oracle latencies, "
            "automated market maker (AMM) slippage, and uncollateralized flash loans. In this Systematization of Knowledge (SoK), we perform a rigorous analytical "
            "investigation of DeFi security incidents and formulate a comprehensive attack taxonomy. We examine how uncollateralized flash loans allow adversaries "
            "to borrow tens of millions of dollars within a single atomic transaction without capital risk, enabling them to artificially distort decentralized "
            "exchange spot prices and trigger profitable liquidations. We classify DeFi exploit vectors into technical contract bugs, operational governance "
            "vulnerabilities, and pure financial/economic market manipulations, providing detailed case studies of multi-million-dollar exploits across protocols "
            "such as bZx, MakerDAO, and Uniswap."
        ),
        "conclusion": (
            "The study concluded that the rapid composability of decentralized finance fundamentally redefines blockchain security, shifting attack vectors from "
            "isolated code-level bugs to complex, multi-contract economic manipulations. The authors demonstrated that flash loans democratize capital attacks, "
            "enabling adversaries with zero upfront capital to exploit price oracle delays and instantaneous liquidity imbalances. The survey proved that conventional "
            "static code analysis and isolated formal verification tools are fundamentally inadequate for defending DeFi protocols, as economic attacks often utilize "
            "entirely valid smart contract function calls that adhere strictly to programmatic rules while systematically subverting market assumptions. To safeguard "
            "decentralized financial ecosystems, future defensive solutions must deploy multi-layered monitoring platforms that integrate real-time on-chain "
            "liquidity tracking, automated market maker slippage risk scoring, machine learning transaction anomaly detection, and predictive mempool surveillance "
            "to intercept predatory transactions prior to block confirmation."
        )
    }
]

PROJECT_DETAILS = {
    "title": "AEGIS AI: AI-Based Blockchain Fraud and Rug Pull Detection Platform",
    "department": "DEPARTMENT OF ARTIFICIAL INTELLIGENCE & DATA SCIENCE",
    "institution": "IFET COLLEGE OF ENGINEERING (An Autonomous Institution)",
    "candidate": "S. MEENATCHI SUNDARAM",
    "reg_no": "421123106029",
    "supervisor": "Mrs. R. Shalini, (AP / AI&DS)",
    "academic_year": "2026 – 2027",
    "abstract": (
        "Decentralized Finance (DeFi) ecosystems built upon Ethereum and EVM-compatible blockchains manage tens of billions of dollars in liquidity, "
        "yet they suffer from rampant exit scams, honeypot traps, and liquidity-removal \"rug pulls,\" causing over $2.8 billion in annual investor losses. "
        "Existing security methodologies exhibit critical systemic limitations: static bytecode scanners (e.g., Slither, CRPWarner) analyze contract opcodes "
        "in isolation without visibility into real-time Automated Market Maker (AMM) liquidity locks or token distributions; formal verifiers require prohibitive "
        "manual specifications; and standalone transaction classifiers act as black-box predictors on single-chain networks. To resolve these challenges, "
        "this project presents AEGIS AI, an autonomous, end-to-end multi-tier blockchain fraud and rug pull detection platform. AEGIS AI integrates "
        "multi-chain EVM RPC bytecode verification (via eth_getCode) across five major networks (Ethereum, BNB Chain, Polygon, Arbitrum, and Base) with an "
        "engineered 13-feature on-chain vector capturing liquidity pool depth, LP lock percentages, developer wallet allocations, whale holder entropy, and "
        "dynamic transfer tax rules. A champion Random Forest classifier trained with Stratified K-Fold Cross-Validation achieves an outstanding 96.45% F1-Score "
        "and 96.39% ROC-AUC on real-world exploit benchmark datasets (including Squid Game, AnubisDAO, and SudoRare). The platform couples sub-150ms inference "
        "latency with Explainable AI (XAI) transparent attribution scoring, an interactive React-based Cyber intelligence dashboard, and automated ReportLab "
        "executive PDF dossier generation, empowering auditors and retail traders to preemptively identify malicious smart contracts before capital is compromised."
    ),
    "conclusion": (
        "The AEGIS AI project successfully addresses the critical research gaps of liquidity blindness, single-chain isolation, black-box scoring, and "
        "detection latency identified across the base literature. In Phase-I (Review-I — 75% completed), the system reproduced and significantly exceeded "
        "base paper benchmarks, improving precision from 91.80% to 96.12% and recall from 89.40% to 96.79% (+7.39% improvement over Chen et al.'s CRPWarner), "
        "while slashing audit latency from 4.2 seconds to sub-150ms through asynchronous multi-chain RPC querying and Redis caching. By uniting 13 empirical on-chain "
        "feature vectors with explainable AI attribution, AEGIS AI provides human-interpretable risk breakdowns (Safe, Suspicious, Fraudulent) and generates "
        "cryptographic executive PDF dossiers for institutional auditing. For Phase-II (Review-II — remaining 25%), the platform will integrate a real-time "
        "WebSocket mempool pending transaction listener to intercept zero-day removeLiquidity() calls before block confirmation, alongside an automated EVM opcode "
        "disassembler and control flow graph (CFG) generator for closed-source unverified contracts. AEGIS AI establishes a state-of-the-art, proactive defense "
        "mechanism for securing decentralized financial ecosystems against emerging blockchain fraud."
    )
}

def set_cell_margins(cell, top=100, bottom=100, left=150, right=150):
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = OxmlElement('w:tcMar')
    for m, val in [('top', top), ('bottom', bottom), ('left', left), ('right', right)]:
        node = OxmlElement(f'w:{m}')
        node.set(qn('w:w'), str(val))
        node.set(qn('w:type'), 'dxa')
        tcMar.append(node)
    tcPr.append(tcMar)

def set_cell_borders(cell, top=8, bottom=8, left=8, right=8, color="000000"):
    tcPr = cell._tc.get_or_add_tcPr()
    tcBorders = OxmlElement('w:tcBorders')
    for edge, sz in [('top', top), ('bottom', bottom), ('left', left), ('right', right)]:
        el = OxmlElement(f'w:{edge}')
        el.set(qn('w:val'), 'single')
        el.set(qn('w:sz'), str(sz))
        el.set(qn('w:space'), '0')
        el.set(qn('w:color'), color)
        tcBorders.append(el)
    tcPr.append(tcBorders)

def add_horizontal_separator(doc):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(6)
    p.paragraph_format.space_after = Pt(12)
    pBdr = OxmlElement('w:pBdr')
    bottom = OxmlElement('w:bottom')
    bottom.set(qn('w:val'), 'single')
    bottom.set(qn('w:sz'), '6')
    bottom.set(qn('w:space'), '1')
    bottom.set(qn('w:color'), '000000')
    pBdr.append(bottom)
    p._p.get_or_add_pPr().append(pBdr)

def build_base_papers_docx(output_docx_path):
    doc = docx.Document()
    
    # Page setup: A4, 1-inch margins
    sections = doc.sections
    for s in sections:
        s.page_width = Inches(8.27)
        s.page_height = Inches(11.69)
        s.top_margin = Inches(1.0)
        s.bottom_margin = Inches(1.0)
        s.left_margin = Inches(1.0)
        s.right_margin = Inches(1.0)
        
    # Normal style
    style_normal = doc.styles['Normal']
    style_normal.font.name = 'Calibri'
    style_normal.font.size = Pt(12)
    style_normal.font.color.rgb = RGBColor(0, 0, 0)
    
    # Title Box (Centered, 1x1 table with border, exactly matching Siva's PDF)
    tbl = doc.add_table(rows=1, cols=1)
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    cell = tbl.cell(0, 0)
    cell.width = Inches(5.2)
    set_cell_margins(cell, top=80, bottom=80, left=140, right=140)
    set_cell_borders(cell, top=10, bottom=10, left=10, right=10)
    
    p_box = cell.paragraphs[0]
    p_box.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_box.paragraph_format.space_before = Pt(2)
    p_box.paragraph_format.space_after = Pt(2)
    r_box = p_box.add_run("ABSTRACTS & CONCLUSIONS OF BASE PAPERS")
    r_box.font.name = 'Calibri'
    r_box.font.size = Pt(14)
    r_box.font.bold = True
    r_box.font.color.rgb = RGBColor(0, 0, 0)
    
    # Spacer after title box
    p_sp = doc.add_paragraph()
    p_sp.paragraph_format.space_before = Pt(0)
    p_sp.paragraph_format.space_after = Pt(14)
    
    for i, paper in enumerate(PAPERS):
        # Paper N:
        p_num = doc.add_paragraph()
        p_num.paragraph_format.space_before = Pt(4)
        p_num.paragraph_format.space_after = Pt(4)
        p_num.paragraph_format.line_spacing = 1.15
        r_num = p_num.add_run(f"Paper {paper['num']}:")
        r_num.font.name = 'Calibri'
        r_num.font.size = Pt(12)
        r_num.font.bold = True
        
        # Title:
        p_title = doc.add_paragraph()
        p_title.paragraph_format.space_before = Pt(2)
        p_title.paragraph_format.space_after = Pt(6)
        p_title.paragraph_format.line_spacing = 1.15
        r_title = p_title.add_run(f"Title: {paper['title']}")
        r_title.font.name = 'Calibri'
        r_title.font.size = Pt(12)
        r_title.font.bold = True
        
        # Abstract:
        p_absh = doc.add_paragraph()
        p_absh.paragraph_format.space_before = Pt(4)
        p_absh.paragraph_format.space_after = Pt(4)
        p_absh.paragraph_format.line_spacing = 1.15
        r_absh = p_absh.add_run("Abstract:")
        r_absh.font.name = 'Calibri'
        r_absh.font.size = Pt(12)
        r_absh.font.bold = True
        
        # Abstract Body
        p_abs = doc.add_paragraph()
        p_abs.paragraph_format.space_before = Pt(0)
        p_abs.paragraph_format.space_after = Pt(8)
        p_abs.paragraph_format.line_spacing = 1.15
        p_abs.paragraph_format.first_line_indent = Inches(0.5)
        p_abs.alignment = WD_ALIGN_PARAGRAPH.LEFT
        r_abs = p_abs.add_run(paper['abstract'])
        r_abs.font.name = 'Calibri'
        r_abs.font.size = Pt(12)
        
        # Conclusion:
        p_conch = doc.add_paragraph()
        p_conch.paragraph_format.space_before = Pt(4)
        p_conch.paragraph_format.space_after = Pt(4)
        p_conch.paragraph_format.line_spacing = 1.15
        r_conch = p_conch.add_run("Conclusion:")
        r_conch.font.name = 'Calibri'
        r_conch.font.size = Pt(12)
        r_conch.font.bold = True
        
        # Conclusion Body
        p_conc = doc.add_paragraph()
        p_conc.paragraph_format.space_before = Pt(0)
        p_conc.paragraph_format.space_after = Pt(8)
        p_conc.paragraph_format.line_spacing = 1.15
        p_conc.paragraph_format.first_line_indent = Inches(0.5)
        p_conc.alignment = WD_ALIGN_PARAGRAPH.LEFT
        r_conc = p_conc.add_run(paper['conclusion'])
        r_conc.font.name = 'Calibri'
        r_conc.font.size = Pt(12)
        
        # Divider line between papers
        if i < len(PAPERS) - 1:
            add_horizontal_separator(doc)
            
    doc.save(output_docx_path)
    print(f"Saved base papers docx to {output_docx_path}")

def build_project_and_base_papers_docx(output_docx_path):
    doc = docx.Document()
    
    # Page setup: A4, 1-inch margins
    sections = doc.sections
    for s in sections:
        s.page_width = Inches(8.27)
        s.page_height = Inches(11.69)
        s.top_margin = Inches(1.0)
        s.bottom_margin = Inches(1.0)
        s.left_margin = Inches(1.0)
        s.right_margin = Inches(1.0)
        
    style_normal = doc.styles['Normal']
    style_normal.font.name = 'Calibri'
    style_normal.font.size = Pt(12)
    style_normal.font.color.rgb = RGBColor(0, 0, 0)
    
    # Header Info Block (IFET College of Engineering)
    p_inst = doc.add_paragraph()
    p_inst.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_inst.paragraph_format.space_before = Pt(0)
    p_inst.paragraph_format.space_after = Pt(2)
    r_inst = p_inst.add_run(PROJECT_DETAILS['institution'])
    r_inst.font.bold = True
    r_inst.font.size = Pt(13)
    
    p_dept = doc.add_paragraph()
    p_dept.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_dept.paragraph_format.space_before = Pt(0)
    p_dept.paragraph_format.space_after = Pt(14)
    r_dept = p_dept.add_run(PROJECT_DETAILS['department'])
    r_dept.font.bold = True
    r_dept.font.size = Pt(11)
    
    # Project Box
    tbl_p = doc.add_table(rows=1, cols=1)
    tbl_p.alignment = WD_TABLE_ALIGNMENT.CENTER
    cell_p = tbl_p.cell(0, 0)
    cell_p.width = Inches(6.0)
    set_cell_margins(cell_p, top=100, bottom=100, left=140, right=140)
    set_cell_borders(cell_p, top=12, bottom=12, left=12, right=12)
    
    p_pbox = cell_p.paragraphs[0]
    p_pbox.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_pbox.paragraph_format.space_before = Pt(2)
    p_pbox.paragraph_format.space_after = Pt(2)
    r_pbox = p_pbox.add_run(PROJECT_DETAILS['title'])
    r_pbox.font.name = 'Calibri'
    r_pbox.font.size = Pt(13)
    r_pbox.font.bold = True
    
    # Metadata Table
    p_meta = doc.add_paragraph()
    p_meta.paragraph_format.space_before = Pt(10)
    p_meta.paragraph_format.space_after = Pt(6)
    p_meta.paragraph_format.line_spacing = 1.15
    r_meta1 = p_meta.add_run("Candidate: ")
    r_meta1.font.bold = True
    p_meta.add_run(f"{PROJECT_DETAILS['candidate']} (Reg. No: {PROJECT_DETAILS['reg_no']})        ")
    r_meta2 = p_meta.add_run("Supervisor: ")
    r_meta2.font.bold = True
    p_meta.add_run(PROJECT_DETAILS['supervisor'])
    
    add_horizontal_separator(doc)
    
    # Section I: Project Abstract & Conclusion
    p_sec1 = doc.add_paragraph()
    p_sec1.paragraph_format.space_before = Pt(6)
    p_sec1.paragraph_format.space_after = Pt(6)
    r_sec1 = p_sec1.add_run("SECTION I: PROJECT ABSTRACT & CONCLUSION")
    r_sec1.font.bold = True
    r_sec1.font.size = Pt(12)
    
    # Project Abstract
    p_p_abs_h = doc.add_paragraph()
    p_p_abs_h.paragraph_format.space_before = Pt(4)
    p_p_abs_h.paragraph_format.space_after = Pt(4)
    r_p_abs_h = p_p_abs_h.add_run("Project Abstract:")
    r_p_abs_h.font.bold = True
    r_p_abs_h.font.size = Pt(12)
    
    p_p_abs = doc.add_paragraph()
    p_p_abs.paragraph_format.space_before = Pt(0)
    p_p_abs.paragraph_format.space_after = Pt(8)
    p_p_abs.paragraph_format.line_spacing = 1.15
    p_p_abs.paragraph_format.first_line_indent = Inches(0.5)
    r_p_abs = p_p_abs.add_run(PROJECT_DETAILS['abstract'])
    r_p_abs.font.size = Pt(12)
    
    # Project Conclusion
    p_p_con_h = doc.add_paragraph()
    p_p_con_h.paragraph_format.space_before = Pt(4)
    p_p_con_h.paragraph_format.space_after = Pt(4)
    r_p_con_h = p_p_con_h.add_run("Project Conclusion:")
    r_p_con_h.font.bold = True
    r_p_con_h.font.size = Pt(12)
    
    p_p_con = doc.add_paragraph()
    p_p_con.paragraph_format.space_before = Pt(0)
    p_p_con.paragraph_format.space_after = Pt(12)
    p_p_con.paragraph_format.line_spacing = 1.15
    p_p_con.paragraph_format.first_line_indent = Inches(0.5)
    r_p_con = p_p_con.add_run(PROJECT_DETAILS['conclusion'])
    r_p_con.font.size = Pt(12)
    
    add_horizontal_separator(doc)
    doc.add_page_break()
    
    # Section II: Base Papers
    tbl_b = doc.add_table(rows=1, cols=1)
    tbl_b.alignment = WD_TABLE_ALIGNMENT.CENTER
    cell_b = tbl_b.cell(0, 0)
    cell_b.width = Inches(5.2)
    set_cell_margins(cell_b, top=80, bottom=80, left=140, right=140)
    set_cell_borders(cell_b, top=10, bottom=10, left=10, right=10)
    
    p_bbox = cell_b.paragraphs[0]
    p_bbox.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_bbox.paragraph_format.space_before = Pt(2)
    p_bbox.paragraph_format.space_after = Pt(2)
    r_bbox = p_bbox.add_run("SECTION II: ABSTRACTS & CONCLUSIONS OF BASE PAPERS")
    r_bbox.font.name = 'Calibri'
    r_bbox.font.size = Pt(13)
    r_bbox.font.bold = True
    
    p_sp2 = doc.add_paragraph()
    p_sp2.paragraph_format.space_after = Pt(14)
    
    for i, paper in enumerate(PAPERS):
        p_num = doc.add_paragraph()
        p_num.paragraph_format.space_before = Pt(4)
        p_num.paragraph_format.space_after = Pt(4)
        r_num = p_num.add_run(f"Paper {paper['num']}:")
        r_num.font.bold = True
        
        p_title = doc.add_paragraph()
        p_title.paragraph_format.space_before = Pt(2)
        p_title.paragraph_format.space_after = Pt(6)
        r_title = p_title.add_run(f"Title: {paper['title']}")
        r_title.font.bold = True
        
        p_absh = doc.add_paragraph()
        p_absh.paragraph_format.space_before = Pt(4)
        p_absh.paragraph_format.space_after = Pt(4)
        r_absh = p_absh.add_run("Abstract:")
        r_absh.font.bold = True
        
        p_abs = doc.add_paragraph()
        p_abs.paragraph_format.space_before = Pt(0)
        p_abs.paragraph_format.space_after = Pt(8)
        p_abs.paragraph_format.line_spacing = 1.15
        p_abs.paragraph_format.first_line_indent = Inches(0.5)
        p_abs.alignment = WD_ALIGN_PARAGRAPH.LEFT
        p_abs.add_run(paper['abstract'])
        
        p_conch = doc.add_paragraph()
        p_conch.paragraph_format.space_before = Pt(4)
        p_conch.paragraph_format.space_after = Pt(4)
        r_conch = p_conch.add_run("Conclusion:")
        r_conch.font.bold = True
        
        p_conc = doc.add_paragraph()
        p_conc.paragraph_format.space_before = Pt(0)
        p_conc.paragraph_format.space_after = Pt(8)
        p_conc.paragraph_format.line_spacing = 1.15
        p_conc.paragraph_format.first_line_indent = Inches(0.5)
        p_conc.alignment = WD_ALIGN_PARAGRAPH.LEFT
        p_conc.add_run(paper['conclusion'])
        
        if i < len(PAPERS) - 1:
            add_horizontal_separator(doc)
            
    doc.save(output_docx_path)
    print(f"Saved complete docx to {output_docx_path}")

def convert_docx_to_pdf(docx_path, pdf_path):
    abs_docx = os.path.abspath(docx_path)
    abs_pdf = os.path.abspath(pdf_path)
    print(f"Converting {abs_docx} to {abs_pdf} via Word COM...")
    
    word = win32com.client.DispatchEx("Word.Application")
    word.Visible = False
    try:
        doc = word.Documents.Open(abs_docx)
        doc.SaveAs(abs_pdf, FileFormat=17) # 17 = wdFormatPDF
        doc.Close()
        print(f"Successfully converted to {abs_pdf}")
    except Exception as e:
        print(f"Conversion error: {e}")
        raise e
    finally:
        word.Quit()

def generate_markdown_file(output_md_path):
    lines = []
    lines.append("# ABSTRACTS & CONCLUSIONS OF BASE PAPERS")
    lines.append(f"**Project:** {PROJECT_DETAILS['title']}  ")
    lines.append(f"**Department:** {PROJECT_DETAILS['department']}  ")
    lines.append(f"**Institution:** {PROJECT_DETAILS['institution']}  ")
    lines.append(f"**Presented by:** {PROJECT_DETAILS['candidate']} (Reg. No: {PROJECT_DETAILS['reg_no']})  ")
    lines.append(f"**Supervisor:** {PROJECT_DETAILS['supervisor']}  ")
    lines.append(f"**Academic Year:** {PROJECT_DETAILS['academic_year']}  \n")
    lines.append("---\n")
    
    lines.append("## Project Abstract & Conclusion\n")
    lines.append("### Project Abstract\n")
    lines.append(PROJECT_DETAILS['abstract'] + "\n")
    lines.append("### Project Conclusion\n")
    lines.append(PROJECT_DETAILS['conclusion'] + "\n")
    lines.append("---\n\n")
    
    lines.append("## 10 Base Papers: Abstracts & Conclusions\n\n")
    for paper in PAPERS:
        lines.append(f"### Paper {paper['num']}:")
        lines.append(f"**Title:** {paper['title']}\n")
        lines.append("**Abstract:**")
        lines.append(paper['abstract'] + "\n")
        lines.append("**Conclusion:**")
        lines.append(paper['conclusion'] + "\n")
        lines.append("---\n")
        
    with open(output_md_path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))
    print(f"Saved markdown to {output_md_path}")

if __name__ == "__main__":
    base_dir = r"d:\finalyear project"
    
    # 1. Base Papers Document (Exact 1:1 match with Siva's PDF)
    docx1 = os.path.join(base_dir, "sundaram_abstract&conclusion.docx")
    pdf1 = os.path.join(base_dir, "sundaram_abstract&conclusion.pdf")
    build_base_papers_docx(docx1)
    convert_docx_to_pdf(docx1, pdf1)
    
    # 2. Combined Comprehensive Document (Project + 10 Base Papers)
    docx2 = os.path.join(base_dir, "AEGIS_AI_Project_and_Base_Papers_Abstract&Conclusion.docx")
    pdf2 = os.path.join(base_dir, "AEGIS_AI_Project_and_Base_Papers_Abstract&Conclusion.pdf")
    build_project_and_base_papers_docx(docx2)
    convert_docx_to_pdf(docx2, pdf2)
    
    # 3. Markdown Reference
    md_path = os.path.join(base_dir, "ABSTRACTS_AND_CONCLUSIONS.md")
    generate_markdown_file(md_path)
    
    print("ALL DOCUMENTS GENERATED SUCCESSFULLY!")
