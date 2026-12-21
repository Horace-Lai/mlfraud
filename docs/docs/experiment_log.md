# Experiment 001 — Initial Baseline

| Field | Value |
|---|---|
| Date | 2026-12-17 |
| Status | Completed |
| Owner | Horace Lai |
| Baseline model | Logistic Regression |
| Random seed | 67 |

## Objective

Establish the first reproducible card-fraud classification baseline, to serve as
the reference point for later feature and model experiments.

## Hypothesis

A simple supervised classifier trained on the available transaction features
will provide a useful fraud-detection baseline. Because fraud is expected to be
imbalanced, accuracy alone is not a sufficient measure of performance.

## Setup

- **Preprocessing:** None
- **Baseline model:** `Logistic Regression(max_iter=1000, random_state=67)`
- **Primary metric:** Precision-recall AUC
- **Secondary metrics:** ROC AUC, Recall, Precision, F1 score
- **Threshold:** `0.5`

## Results

| Metric | Score |
|---|---:|
| Precision-recall AUC | 0.6716 |
| ROC AUC | 0.9341 |
| Precision | 0.8154 |
| Recall | 0.5408 |
| F1 | 0.6503 |

## Observations

- At threshold 0.5, precision (0.8154) is substantially higher than recall
  (0.5408): the model is conservative and misses roughly half of frauds.
- The solver did not converge within `max_iter=1000` (convergence warning).
  Coefficients may not be at the optimum, so this baseline is a lower bound
  rather than a tuned result.
- ROC AUC scored high(0.9341), but almost certain that it is inflatted by true
  negatives.
- Recall(0.5408) tells us we only caught ~54% fraud cases, while Precision(0.8154)
  tells us that the cases labeled as fraud is ~81.5% indeed fraud.



## Next Steps

1. Add feature scaling and/or raise `max_iter` to resolve non-convergence.
2. Tune the decision threshold to trade precision for recall.
3. Try class weighting or resampling to improve recall.

# Experiment 002 — Class-Weighted Logistic Regression

| Field | Value |
|---|---|
| Date | 2026-12-21 |
| Status | Completed |
| Owner | Horace Lai |
| Baseline model | Logistic Regression with balanced class weights |
| Random seed | 67 |

## Objective

Test whether balancing class weights improves fraud detection compared with the
unweighted logistic regression in Experiment 001.

## Hypothesis

Giving the minority fraud class more weight will increase fraud recall, possibly
at the cost of precision.

## Setup

- **Preprocessing:** None
- **Model:** `LogisticRegression(max_iter=1000, class_weight="balanced", random_state=67)`
- **Primary metric:** Precision-recall AUC
- **Secondary metrics:** ROC AUC, recall, precision, F1 score
- **Threshold:** `0.5`

## Results

| Metric | Score |
|---|---:|
| Precision-recall AUC | 0.7010 |
| ROC AUC | 0.9753 |
| Precision | 0.0596 |
| Recall | 0.8673 |
| F1 | 0.1115 |

## Comparison with Experiment 001

| Metric | Experiment 001 | Experiment 002 | Change |
|---|---:|---:|---:|
| Precision-recall AUC | 0.6716 | **0.7010** | **+0.0294** |
| ROC AUC | 0.9341 | **0.9753** | **+0.0412** |
| Precision | 0.8154 | **0.0596** | **-0.7558** |
| Recall | 0.5408 | **0.8673** | **+0.3265** |
| F1 | 0.6503 | **0.1115** | **-0.5388** |

**Standout changes:** recall increased by **32.65 percentage points**, while
precision fell by **75.58 percentage points**. PR AUC improved by **0.0294**.
All metric changes are absolute differences on the 0–1 scale.
Both runs also emitted a convergence warning after reaching `max_iter=1000`.

## Observations

<!-- Add your interpretation and observations here. -->
- After using 'balanced', the logistic regression model focused more on the minority    
  class, thus the precision is much lower, only at 5%, and so is the F1 score. 
- This is fine, since we are still using the PR-AUC as our primary metric. ROC is   
  inflated by negatives
- Recall still caught 86.7% of frauds, but precision at ~6% shows that we are flagging 
  too much as frauds.


## Next Steps

1. Add feature scaling and rerun the unweighted and balanced models with the same
   train/validation split and random seed; confirm whether scaling resolves the
   convergence warning.
2. Inspect the balanced model's precision-recall curve and evaluate several
   decision thresholds. Record precision, recall, F1, and the confusion matrix
   to identify a more useful false-positive/recall trade-off than the current
   threshold of `0.5`.
3. If threshold tuning does not provide a suitable trade-off, test intermediate
   class weights and compare their PR AUC and threshold-dependent metrics on the
   same validation split.


