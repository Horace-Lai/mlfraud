from pathlib import Path

import joblib
import pandas as pd
from sklearn.metrics import (
    average_precision_score,
    confusion_matrix,
    f1_score,
    fbeta_score,
    precision_score,
    recall_score,
    roc_auc_score,
)
from sklearn.model_selection import train_test_split
from xgboost import XGBClassifier

PROJECT_ROOT = Path(__file__).resolve().parents[1]
DATA_PATH = PROJECT_ROOT / "data" / "raw" / "creditcard.csv"
MODEL_PATH = PROJECT_ROOT / "models" / "xgb_final_exp008.pkl"
RANDOM_STATE = 67


def report_metrics(
    split_name: str,
    y_true,
    y_pred,
    y_prob,
    include_f2: bool = False,
) -> None:
    print(f"\n{split_name} metrics")
    print(f"PR_AUC:    {average_precision_score(y_true, y_prob):.4f}")
    print(f"ROC_AUC:   {roc_auc_score(y_true, y_prob):.4f}")
    print(f"Precision: {precision_score(y_true, y_pred):.4f}")
    print(f"Recall:    {recall_score(y_true, y_pred):.4f}")
    print(f"F1:        {f1_score(y_true, y_pred):.4f}")
    if include_f2:
        print(f"F2:        {fbeta_score(y_true, y_pred, beta=2):.4f}")
    print("Confusion matrix (rows=true [0, 1], columns=predicted [0, 1]):")
    print(confusion_matrix(y_true, y_pred, labels=[0, 1]))


def main() -> None:
    df = pd.read_csv(DATA_PATH)
    if "Class" not in df.columns:
        raise ValueError(f"Expected target column 'Class' in {DATA_PATH}")

    X = df.drop(columns="Class")
    y = df["Class"]

    X_train, X_tmp, y_train, y_tmp = train_test_split(
        X,
        y,
        test_size=0.30,
        stratify=y,
        random_state=RANDOM_STATE,
    )
    X_val, X_test, y_val, y_test = train_test_split(
        X_tmp,
        y_tmp,
        test_size=0.50,
        stratify=y_tmp,
        random_state=RANDOM_STATE,
    )

    print(f"Train size: {len(X_train)} samples")
    print(f"Validation size: {len(X_val)} samples")
    print(f"Test size: {len(X_test)} samples")
    print(f"Train fraud rate: {y_train.mean() * 100:.4f}%")
    print(f"Validation fraud rate: {y_val.mean() * 100:.4f}%")
    print(f"Test fraud rate: {y_test.mean() * 100:.4f}%")

    class_weight_ratio = (y_train == 0).sum() / (y_train == 1).sum()
    scale_pos_weight = class_weight_ratio / 4
    print(f"Selected scale_pos_weight (training class ratio / 4): {scale_pos_weight:.6f}")

    best_model = XGBClassifier(
        colsample_bytree=0.8,
        eval_metric="aucpr",
        learning_rate=0.05,
        max_depth=5,
        n_estimators=300,
        n_jobs=-1,
        random_state=RANDOM_STATE,
        scale_pos_weight=scale_pos_weight,
        subsample=0.8,
        tree_method="hist",
    )
    best_model.fit(X_train, y_train)
    print("Trained final XGBoost model with the selected Experiment 008 parameters.")

    val_pred = best_model.predict(X_val)
    val_prob = best_model.predict_proba(X_val)[:, 1]
    report_metrics("Validation", y_val, val_pred, val_prob)

    test_pred = best_model.predict(X_test)
    test_prob = best_model.predict_proba(X_test)[:, 1]
    report_metrics("Final test", y_test, test_pred, test_prob, include_f2=True)

    MODEL_PATH.parent.mkdir(parents=True, exist_ok=True)
    joblib.dump(best_model, MODEL_PATH)
    print(f"\nSaved final model: {MODEL_PATH}")


if __name__ == "__main__":
    main()