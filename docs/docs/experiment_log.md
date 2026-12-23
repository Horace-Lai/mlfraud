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

- After using 'balanced', the logistic regression model focused more on the minority    
  class, thus the precision is much lower, only at 5%, and so is the F1 score. 
- This is fine, since we are still using the PR-AUC as our primary metric. ROC is   
  inflated by negatives
- Recall still caught 86.7% of frauds, but precision at ~6% shows that we are flagging 
  too much as frauds.


## Next Steps

1. Use the scaled balanced model from Experiment 003 to inspect the
   precision-recall curve and evaluate alternative decision thresholds.
2. Record precision, recall, F1, and the confusion matrix at candidate
   thresholds to identify a more useful false-positive/recall trade-off.

# Experiment 003 — Scaled Class-Weighted Logistic Regression

| Field | Value |
|---|---|
| Date | 2026-12-22 |
| Status | Completed |
| Owner | Horace Lai |
| Baseline model | Logistic Regression with balanced class weights |
| Random seed | 67 |

## Objective

Resolve the convergence warning from Experiment 002 by scaling the features,
while keeping the model and validation threshold unchanged.

## Hypothesis

Applying robust feature scaling will help logistic regression converge and
retain the high fraud recall seen with balanced class weights.

## Setup

- **Preprocessing:** `RobustScaler`; fit on training features and applied to validation features
- **Model:** `LogisticRegression(max_iter=1000, class_weight="balanced", random_state=67)`
- **Primary metric:** Precision-recall AUC
- **Secondary metrics:** ROC AUC, recall, precision, F1 score
- **Threshold:** `0.5`

## Results

| Metric | Score |
|---|---:|
| Precision-recall AUC | 0.6989 |
| ROC AUC | 0.9764 |
| Precision | 0.0707 |
| Recall | 0.8673 |
| F1 | 0.1308 |

## Comparison with Experiment 002

| Metric | Experiment 002 | Experiment 003 | Change |
|---|---:|---:|---:|
| Precision-recall AUC | 0.7010 | 0.6989 | -0.0021 |
| ROC AUC | 0.9753 | **0.9764** | **+0.0011** |
| Precision | 0.0596 | **0.0707** | **+0.0111** |
| Recall | 0.8673 | 0.8673 | 0.0000 |
| F1 | 0.1115 | **0.1308** | **+0.0193** |

**Convergence:** The scaled run completed without the convergence warning
reported in Experiment 002. Recall was unchanged; precision and F1 increased,
while PR AUC decreased slightly.

## Observations

- After using RobustScaler(), the model converged successfully, and precision    
  increased. So time and amount is also very useful for detecting fraud.
- The current threshold is 0.5 and assumes equal class priors. 

## Next Steps

1. Tune the decision threshold for the scaled, class-weighted model using its
   validation-set precision-recall curve.
2. Compare candidate thresholds using precision, recall, F1, and the confusion
   matrix; select a threshold based on the acceptable false-positive/recall
   trade-off.

# Experiment 004 — Baseline Logistic Regression with F2 Threshold Tuning

| Field | Value |
|---|---|
| Date | 2026-12-22 |
| Status | Completed |
| Owner | Horace Lai |
| Base model | Experiment 001: unscaled, unweighted Logistic Regression |
| Threshold objective | Maximize F2 to prioritize recall |
| Random seed | 67 |

## Objective

Tune the decision threshold for the original baseline model, focusing on
catching more fraud cases while tracking the associated false positives.

## Hypothesis

Selecting the threshold that maximizes F2 will favor recall over precision,
because F2 weights recall more heavily, and should provide a more suitable
operating point than the default threshold of `0.5`.

## Setup

- **Preprocessing and model:** Same as Experiment 001; `base_lr` is
  `LogisticRegression(max_iter=1000, random_state=67)` with no feature scaling
  or class weighting
- **Probability scores:** `y_val_prob = base_lr.predict_proba(X_val)[:, 1]`
- **Threshold tuning data:** Validation set
- **Threshold selection metric:** F2 score (`beta=2`)
- **Base threshold for comparison:** `0.5`

## Results

| Result | Value |
|---|---:|
| F2-maximizing threshold | 0.061325 |
| Precision-recall AUC | 0.6716 |
| ROC AUC | 0.9341 |
| Precision at selected threshold | 0.6698 |
| Recall at selected threshold | 0.7245 |
| F2 at selected threshold | 0.7129 |
| F1 at selected threshold | 0.6961 |

The latest evaluation cell correctly calculates precision, recall, and F1 from
`tuned_y_val_pred`. PR AUC and ROC AUC match Experiment 001 because changing
the decision threshold does not change the probability scores.

## Comparison with Experiment 001 at Threshold 0.5

| Metric | Experiment 001 (0.5) | Experiment 004 (0.061325) | Change |
|---|---:|---:|---:|
| Precision | 0.8154 | 0.6698 | -0.1456 |
| Recall | 0.5408 | 0.7245 | +0.1837 |
| F1 | 0.6503 | 0.6961 | +0.0458 |

The tuned threshold increased recall by **18.37 percentage points**, while
precision decreased by **14.56 percentage points**. Reporting F2 is optional.

## Observations

- Since ROC and PR AUC are threshold independent, they did not change.
- Recall increases as expected and precision decreased due to more cases being 
  classified as frauds.

## Next Steps

1. Train a Random Forest classifier using the same train/validation split.
2. Record its PR AUC, ROC AUC, precision, recall, F1, and confusion matrix to
   compare it with the logistic-regression experiments.

# Experiment 005 — Class-Weighted Random Forest

| Field | Value |
|---|---|
| Date | 2026-12-23 |
| Status | Completed |
| Owner | Horace Lai |
| Model | `RandomForestClassifier` |
| Random seed | 67 |

## Objective

Test a class-weighted Random Forest on the same train/validation split and
compare its fraud-detection performance with the logistic regression models.

## Hypothesis

Using balanced class weights with a Random Forest will identify fraud patterns
and improve the precision-recall trade-off.

## Setup

- **Preprocessing:** None
- **Model:** `RandomForestClassifier(n_estimators=100, class_weight="balanced", random_state=67, n_jobs=-1)`
- **Prediction rule:** `rf.predict(X_val)` default class prediction
- **Primary metric:** Precision-recall AUC
- **Secondary metrics:** ROC AUC, precision, recall, F1 score
- **Data split:** Same stratified train/validation split as Experiments 001–004

## Results

| Metric | Score |
|---|---:|
| Precision-recall AUC | 0.8055 |
| ROC AUC | 0.9218 |
| Precision | 0.9155 |
| Recall | 0.6633 |
| F1 | 0.7692 |

## Comparison with Earlier Experiments

| Metric | Experiment 002 | Experiment 003 | Experiment 004 | Experiment 005 |
|---|---:|---:|---:|---:|
| Precision-recall AUC | 0.7010 | 0.6989 | 0.6716 | **0.8055** |
| Precision | 0.0596 | 0.0707 | 0.6698 | **0.9155** |
| Recall | **0.8673** | **0.8673** | 0.7245 | 0.6633 |
| F1 | 0.1115 | 0.1308 | 0.6961 | **0.7692** |

## Observations

- PR AUC is the highest (0.8055), so the model performs well across
  different score thresholds.
- But Recall is 66.33%, lower than expected with balanced class weights. It is
  below experiments with LR.
- Precision is high at 91.55%, meaning the model is better at not  
  misclassifying legits as frauds, but we want Recall to be high.

## Next Steps

1. Train an XGBoost classifier using the same train/validation split.
2. Record its PR AUC, ROC AUC, precision, recall, F1, and confusion matrix to
   compare it with the Random Forest and logistic-regression models.

# Experiment 006 — Class-Weighted XGBoost

| Field | Value |
|---|---|
| Date | 2026-12-23 |
| Status | Completed |
| Owner | Horace Lai |
| Model | `XGBClassifier` |
| Random seed | 67 |

## Objective

Evaluate XGBoost with class-imbalance weighting on the same train/validation
split, then compare it with the Random Forest and logistic-regression models.

## Hypothesis

Using `scale_pos_weight` to account for the class imbalance will help XGBoost
detect more fraud cases while maintaining high precision and PR AUC.

## Setup

- **Preprocessing:** None
- **Model:** `XGBClassifier(n_estimators=100, eval_metric="aucpr", random_state=67, n_jobs=-1, tree_method="hist")`
- **Class-imbalance handling:** `scale_pos_weight` set to the number of
  legitimate training rows divided by the number of fraud training rows
- **Prediction rule:** `xgb.predict(X_val)` default class prediction
- **Primary metric:** Precision-recall AUC
- **Secondary metrics:** ROC AUC, precision, recall, F1 score
- **Data split:** Same stratified train/validation split as previous experiments

## Results

| Metric | Score |
|---|---:|
| Precision-recall AUC | 0.8165 |
| ROC AUC | 0.9717 |
| Precision | 0.9259 |
| Recall | 0.7653 |
| F1 | 0.8380 |

## Comparison with Experiment 005

| Metric | Experiment 005 | Experiment 006 | Change |
|---|---:|---:|---:|
| Precision-recall AUC | 0.8055 | **0.8165** | **+0.0110** |
| ROC AUC | 0.9218 | **0.9717** | **+0.0499** |
| Precision | 0.9155 | **0.9259** | **+0.0104** |
| Recall | 0.6633 | **0.7653** | **+0.1020** |
| F1 | 0.7692 | **0.8380** | **+0.0688** |

## Observations

- PR AUC is the highest so far at **0.8165**, slightly above the Random Forest
  result of **0.8055**.
- Recall improved to **76.53%** from the Random Forest's **66.33%**, but it is
  still below the **86.73%** recall from Experiments 002 and 003.
- The model caught **75 of 98** fraud cases and missed **23**, with **6** false
  positives. Precision remained high at **92.59%**.

## Next Steps

1. Tune XGBoost hyperparameters on the same train/validation split, starting
   with `n_estimators`, `max_depth`, `learning_rate`, `min_child_weight`,
   `subsample`, and `colsample_bytree`; keep `scale_pos_weight` based on the
   training-set class balance.
2. Compare configurations using PR AUC as the primary metric, while tracking
   recall, precision, F1, and the confusion matrix.

# Experiment 007 — Final Tuned XGBoost Model

| Field | Value |
|---|---|
| Date | 2026-12-23 |
| Status | Superseded by Experiment 008 (three-way split) |
| Owner | Horace Lai |
| Model | `XGBClassifier` selected by `GridSearchCV` |
| Random seed | 67 |
| Selection metric | 5-fold cross-validated average precision (PR AUC) |

## Objective

Tune the XGBoost hyperparameters and select the best-performing model as the
project's final model.

## Hypothesis

Cross-validated tuning of XGBoost will improve fraud detection over the initial
configuration, while maintaining a useful balance of recall and precision.

## Setup

- **Preprocessing:** None
- **Validation:** `StratifiedKFold(n_splits=5, shuffle=True, random_state=67)`
- **Search:** `GridSearchCV`, 144 parameter combinations, scored by
  `average_precision` (720 total fits)
- **Selected parameters:**
  - `n_estimators`: 300
  - `max_depth`: 5
  - `learning_rate`: 0.05
  - `subsample`: 0.8
  - `colsample_bytree`: 0.8
  - `scale_pos_weight`: 577.2868
- **Other model settings:** `eval_metric="aucpr"`, `tree_method="hist"`,
  `random_state=67`, `n_jobs=-1`

## Results

| Metric | Score |
|---|---:|
| Best cross-validation PR AUC | 0.8671 |
| Validation PR AUC | 0.8027 |
| Validation ROC AUC | 0.9824 |
| Validation precision | 0.8791 |
| Validation recall | 0.8163 |
| Validation F1 | 0.8466 |

Validation confusion matrix (rows = actual `[legitimate, fraud]`; columns =
predicted in the same order):

|  | Predicted legitimate | Predicted fraud |
|---|---:|---:|
| Actual legitimate | 56,853 | 11 |
| Actual fraud | 18 | 80 |

## Comparison with Experiment 006

| Metric | Experiment 006 | Experiment 007 | Change |
|---|---:|---:|---:|
| Validation PR AUC | 0.8165 | 0.8027 | -0.0138 |
| Validation ROC AUC | 0.9717 | **0.9824** | **+0.0107** |
| Validation precision | 0.9259 | 0.8791 | -0.0468 |
| Validation recall | 0.7653 | **0.8163** | **+0.0510** |
| Validation F1 | 0.8380 | **0.8466** | **+0.0086** |

## Observations

- The selected model achieved the best 5-fold CV PR AUC of **0.8671**.
- On the validation set, PR AUC was **0.8027** and recall improved to
  **81.63%** from Experiment 006's **76.53%**.
- Precision decreased to **87.91%**, while F1 increased slightly to **0.8466**.
- These results used the earlier split. The final held-out test evaluation
  after changing to the three-way split is recorded in Experiment 008; compare
  the two experiments cautiously because their data partitions differ.

## Next Steps

The final three-way-split evaluation and saved model are recorded in
Experiment 008. These results are from the earlier split and are retained as
historical results, not compared directly with Experiment 008.

# Experiment 008 — Final XGBoost Model (Three-Way Split)

| Field | Value |
|---|---|
| Date | 2026-12-24 |
| Status | Final model selected, evaluated, and saved |
| Owner | Horace Lai |
| Model | Best `XGBClassifier` from `GridSearchCV` |
| Random seed | 67 |
| Prediction rule | `best.predict(X_test)` default threshold |
| Saved artifact | `models/xgb_final_exp008.pkl` |

## Objective

Select the tuned XGBoost model, evaluate it on a held-out test set, and save
the final estimator for reproducible use.

## Setup

- **Split:** Stratified 70% train, 15% validation, 15% test
- **Split sizes:** 199,364 train; 42,721 validation; 42,722 test
- **Split random state:** 67
- **Model selection:** 5-fold `StratifiedKFold` cross-validation with
  `GridSearchCV`, scored by `average_precision`
- **Best cross-validation PR AUC:** 0.8643
- **Selected parameters:**
  - `n_estimators`: 300
  - `max_depth`: 5
  - `learning_rate`: 0.05
  - `subsample`: 0.8
  - `colsample_bytree`: 0.8
  - `scale_pos_weight`: 144.6366
  - `eval_metric`: `"aucpr"`
  - `tree_method`: `"hist"`
- **Validation PR AUC:** 0.8738
- **Saving:** `joblib.dump(best, "../models/xgb_final_exp008.pkl")`

## Validation Results

| Metric | Score |
|---|---:|
| PR AUC | 0.8738 |
| ROC AUC | 0.9883 |
| Precision | 0.9143 |
| Recall | 0.8649 |
| F1 | 0.8889 |

## Final Test Results

| Metric | Score |
|---|---:|
| PR AUC | 0.8026 |
| ROC AUC | 0.9913 |
| Precision | 0.9298 |
| Recall | 0.7162 |
| F1 | 0.8092 |
| F2 | 0.7507 |

Test confusion matrix (rows = actual `[legitimate, fraud]`; columns =
predicted in the same order):

|  | Predicted legitimate | Predicted fraud |
|---|---:|---:|
| Actual legitimate | 42,644 | 4 |
| Actual fraud | 21 | 53 |

## Observations

- The final test PR AUC is **0.8026**; the model correctly identified **53 of
  74** fraud cases and missed **21**, with **4** false positives.
- Test recall (**71.62%**) is lower than validation recall (**86.49%**), while
  test precision remains high (**92.98%**).
- The test metrics use `best.predict(X_test)` with XGBoost's default decision
  rule. The saved artifact contains the fitted model only.
- Experiments 001–007 contain results from the earlier split; compare them
  cautiously with this final three-way-split evaluation.

## Final Artifact

The fitted model is saved at `models/xgb_final_exp008.pkl`. Reload it with
`joblib.load` to use the final estimator.


