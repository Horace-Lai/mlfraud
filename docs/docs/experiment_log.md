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



