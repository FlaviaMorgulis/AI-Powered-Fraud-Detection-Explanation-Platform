import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, precision_score, recall_score, confusion_matrix
import joblib
import os

DATA_PATH = os.path.join(os.path.dirname(
    __file__), '..', 'data', 'sample_transactions.csv')
MODEL_OUT = os.path.join(os.path.dirname(
    __file__), '..', 'models', 'model.pkl')


def load_data():
    df = pd.read_csv(DATA_PATH)
    return df


def preprocess(df):
    # Simple feature engineering: step, amount, type->int
    type_map = {'PAYMENT': 0, 'TRANSFER': 1, 'CASH_OUT': 2,
                'DEBIT': 3, 'CASH_IN': 4, 'OTHER': 5}
    df['type_code'] = df['type'].map(type_map).fillna(5).astype(int)
    X = df[['step', 'amount', 'type_code']].values
    y = df['isFraud'].values
    return X, y


if __name__ == '__main__':
    df = load_data()
    X, y = preprocess(df)
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.25, random_state=42, stratify=y)

    model = RandomForestClassifier(n_estimators=100, random_state=42)
    model.fit(X_train, y_train)

    preds = model.predict(X_test)
    probs = model.predict_proba(X_test)[:, 1]

    print('Accuracy:', accuracy_score(y_test, preds))
    print('Precision:', precision_score(y_test, preds, zero_division=0))
    print('Recall:', recall_score(y_test, preds, zero_division=0))
    print('Confusion matrix:\n', confusion_matrix(y_test, preds))

    os.makedirs(os.path.dirname(MODEL_OUT), exist_ok=True)
    joblib.dump(model, MODEL_OUT)
    print('Saved model to', MODEL_OUT)
