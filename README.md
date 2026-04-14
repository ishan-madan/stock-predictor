# Stock Movement Prediction with Machine Learning & Deep Learning

## Overview

This project builds a machine learning pipeline to predict short-term stock price movements using historical market data. It combines feature engineering, classical machine learning (Random Forest, XGBoost-ready), and a neural network model to classify next-day price movement into three categories:

- **0 → Large negative movement**
- **1 → Small / neutral movement**
- **2 → Large positive movement**

The project focuses heavily on handling **class imbalance**, which is a major challenge in financial prediction tasks.

---

## Problem Statement

Given historical stock data (OHLCV), the goal is to predict the **next-day return direction** using engineered features such as:

- Rolling returns  
- Moving averages  
- Volatility  
- Volume changes  
- Lagged returns  

---

## Data Processing Pipeline

### 1. Data Loading
- CSV file: `combined_data.csv`
- Sorted by `Ticker` and `Date`

### 2. Feature Engineering
For each stock ticker:

- Returns:
  - 1-day return
  - 3-day return
- Moving Averages:
  - 5-day MA
  - 10-day MA
- Volatility:
  - 5-day rolling standard deviation

---

## Volume Features
- Percentage change in volume

---

## Target Variable

We classify next-day returns into 3 classes:

```text
if return >  1.5% → Class 2
if return < -1.5% → Class 0
else              → Class 1
```

This creates a highly imbalanced dataset.

---

## ⚖️ Handling Class Imbalance

### 1. SMOTE Oversampling
Applied to training data to balance class distribution.

### 2. Evaluation Focus
- Macro F1-score  
- Confusion matrix  
- Precision / recall  

---

## Random Forest Model

### Setup:
- GridSearchCV for tuning
- n_estimators, max_depth, min_samples_split, min_samples_leaf

### Training:
- Uses SMOTE-balanced data
- Evaluated on untouched test set

---

## 🧠 Neural Network Model

### Architecture:
- Input → 64 neurons
- Hidden → 32 neurons
- Output → 3 classes
- ReLU + Dropout

---


## Training Setup

- Optimizer: Adam  
- LR: 1e-4  
- Loss: Focal Loss (handles imbalance)

Focal Loss improves learning on hard examples and reduces majority-class dominance.

---

## Evaluation Metrics

- Accuracy (secondary)
- Macro F1-score (primary)
- Confusion matrix

---

## Experimental Setup

- Train/test split by time:
  - Train: before 2025-01-01
  - Test: after 2025-01-01
- StandardScaler normalization
- No data leakage

---

## Results Summary

| Model | Strengths | Weaknesses |
|------|----------|-------------|
| Random Forest | Strong baseline | Sensitive to imbalance |
| Neural Net | Flexible | Needs tuning |

---

## Key Improvements

- SMOTE oversampling
- Feature engineering
- GridSearchCV tuning
- Focal Loss
- Time-based validation split

---

## Future Work

- Add XGBoost / LightGBM
- Ensemble stacking
- Threshold tuning
- LSTM / Transformer models
- Feature selection
- Probability calibration

---

## Limitations

- Market noise and non-stationarity
- No sentiment or macro data
- Only OHLCV-based features


---