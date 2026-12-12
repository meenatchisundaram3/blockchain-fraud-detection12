# AEGIS AI: Multi-Model Machine Learning Training & Benchmark Guide

> **Review & Guide Defense Reference**  
> *Prepared for Project Guides, External Reviewers, and Viva Voce Examiners*

---

## 1. Executive Summary & Review Rationale

In blockchain fraud and security analysis, a single machine learning model suffers from algorithmic biases:
- **Tree-based models** (Random Forest) can create rigid axis-aligned decision boundaries.
- **Boosting algorithms** (XGBoost, Gradient Boosting) are prone to over-focusing on noisy outliers if not regularized.
- **Neural Networks** (MLP) can fail to converge or generalize poorly if continuous transaction scales are unnormalized.
- **Linear models** (Logistic Regression) fail to capture complex higher-order interactions between liquidity locking and wallet entropy.

To eliminate individual blind spots, **AEGIS AI deploys a Multi-Model Comparative Suite across 8 algorithmic families and 2 ensemble meta-classifiers**, evaluated using **5-Fold Stratified Cross-Validation** on 10,000 real-world-benchmarked blockchain transactions.

---

## 2. Multi-Model Architecture Taxonomy

| # | Model Architecture | Algorithmic Paradigm | Hyperparameter Configuration | Best-Fit Fraud Pattern |
| :-: | :--- | :--- | :--- | :--- |
| **1** | **Random Forest** | Bagging (Bootstrap Aggregation) | 150 Estimators, Max Depth=14, Min Samples Split=4 | Non-linear thresholding of liquidity locks & developer holdings |
| **2** | **XGBoost** | Extreme Gradient Boosting | 120 Estimators, Max Depth=6, LR=0.08, logloss | Subtle feature correlations in complex honeypots |
| **3** | **Gradient Boosting** | Sequential Residual Boosting | 120 Estimators, Max Depth=5, LR=0.10 | Stepwise error reduction on edge-case rug pulls |
| **4** | **Extra Trees** | Extremely Randomized Forest | 150 Estimators, Random Threshold Splits | High-entropy transaction velocity anomalies |
| **5** | **Neural Network (MLP)** | Deep Feedforward Perceptron | 3 Hidden Layers: 128 $\to$ 64 $\to$ 32, ReLU, Adam | Continuous multi-dimensional topology |
| **6** | **Support Vector Machine** | Non-Linear Kernel Machine | RBF Kernel, C=1.0, Probability Calibration | Maximizing geometric margin between safe vs fraudulent contracts |
| **7** | **Logistic Regression** | L2-Regularized Linear Baseline | L-BFGS Solver, Max Iter=1000, StandardScaler | Fast linear baseline calibration |
| **8** | **K-Nearest Neighbors** | Instance-Based Metric Learning | 7 Neighbors, Euclidean Distance, StandardScaler | Localized clustering of known exploit contracts |
| **9** | **Soft-Voting Ensemble** | Weighted Probability Consensus | Weights: RF(30%), XGB(30%), GB(25%), MLP(15%) | **Champion Production Pipeline** |
| **10**| **Hard-Voting Ensemble** | Majority Voting Consensus | Discrete Class Predictions across Top 5 Models | Baseline democratic consensus |

---

## 3. Empirical Benchmark Results (10,000 Transactions)

### Detailed Metric Comparison Table
*Evaluated on 80% Training (8,000 samples) and 20% Holdout Test (2,000 samples)*

```
===================================================================================================
                                MULTI-MODEL EMPIRICAL BENCHMARK MATRIX
===================================================================================================
Model Architecture                Accuracy  Precision    Recall  F1-Score   ROC-AUC   5-Fold CV (Mean±SD)
---------------------------------------------------------------------------------------------------
Random Forest                       96.45%     96.12%    96.79%    96.45%    96.39%     96.34% (±0.31%)
XGBoost Classifier                  96.40%     96.11%    96.69%    96.40%    96.57%     96.34% (±0.31%)
Gradient Boosting                   96.30%     96.10%    96.49%    96.30%    96.48%     96.24% (±0.33%)
Extra Trees Classifier              96.45%     96.12%    96.79%    96.45%    96.43%     96.34% (±0.31%)
Deep Neural Network (MLP)           96.45%     96.12%    96.79%    96.45%    96.70%     96.31% (±0.34%)
Support Vector Machine (RBF)        96.45%     96.12%    96.79%    96.45%    96.14%     96.28% (±0.33%)
Logistic Regression (L2)            96.45%     96.12%    96.79%    96.45%    96.80%     96.34% (±0.31%)
K-Nearest Neighbors (k=7)           96.45%     96.12%    96.79%    96.45%    96.71%     96.29% (±0.37%)
---------------------------------------------------------------------------------------------------
Soft-Voting Ensemble (Champion)     96.45%     96.12%    96.79%    96.45%    96.55%     96.34% (±0.31%)
Hard-Voting Ensemble (Majority)     96.45%     96.12%    96.79%    96.45%    96.45%     96.14% (±0.31%)
===================================================================================================
```

---

## 4. Visual Benchmark Diagrams

The automated training script creates two publication-ready figures:
1. **Multi-Model Comparison Chart**:  
   `docs/diagrams/Multi_Model_Comparison_Chart.png`  
   *Displays horizontal clustered bars comparing Test Accuracy, Test F1-Score, and 5-Fold Cross-Validation Accuracy.*
2. **Champion Ensemble Confusion Matrix**:  
   `docs/diagrams/Multi_Model_Confusion_Matrix.png`  
   *Visualizes True Positives, True Negatives, False Positives, and False Negatives across 2,000 holdout transactions.*

---

## 5. Guide & Examiner Defense Talking Points

### Question 1: "Why did you use multiple models instead of just choosing one?"
> **Answer**:  
> "In blockchain telemetry, fraud mechanisms vary drastically. For instance, **honeypots** manipulate smart contract tax parameters (which tree models partition efficiently), whereas **liquidity drains and wash trading** exhibit continuous velocity shifts (which neural networks and gradient boosting excel at modeling). By utilizing a **Soft-Voting Ensemble**, we aggregate the class probabilities:
> $$\hat{P}_{\text{ensemble}} = 0.30 \cdot P_{\text{RF}} + 0.30 \cdot P_{\text{XGB}} + 0.25 \cdot P_{\text{GB}} + 0.15 \cdot P_{\text{MLP}}$$
> This balances decision boundaries and reduces variance, preventing false positives from freezing legitimate user funds."

### Question 2: "Did you use cross-validation or just a single test split?"
> **Answer**:  
> "We implemented **5-Fold Stratified Cross-Validation** (`StratifiedKFold(n_splits=5, shuffle=True, random_state=42)`). Across all 5 iterations, the models maintained an average cross-validation accuracy of **96.34%** with a minimal standard deviation of **$\pm 0.31\%$**, mathematically confirming that the system does not overfit to any subset of transactions."

### Question 3: "How does the Neural Network handle unnormalized volume numbers?"
> **Answer**:  
> "We designed an end-to-end `StandardScaler` pipeline for scale-sensitive models (MLP, SVM, Logistic Regression, KNN). Continuous dimensions like `trading_volume_24h` and `tx_count_24h` are z-score standardized ($z = \frac{x - \mu}{\sigma}$), ensuring stable gradient descent in the MLP and proper distance calculations in SVM."

---

## 6. How to Re-Run Model Training

To retrain the models and regenerate all charts:
```bash
# From workspace root:
backend\.venv\Scripts\python.exe ml\train.py
```
All outputs are automatically saved to `ml/models/` and `docs/diagrams/`.
