import joblib
import os

MODEL_PATH = os.getenv('MODEL_PATH', os.path.join(
    os.path.dirname(__file__), '..', 'models', 'model.pkl'))


def load_model(path=None):
    p = path or MODEL_PATH
    if not os.path.exists(p):
        raise FileNotFoundError('Model not found at ' + p)
    return joblib.load(p)


def predict_transaction(tx, model=None):
    model = model or load_model()
    type_map = {'PAYMENT': 0, 'TRANSFER': 1, 'CASH_OUT': 2,
                'DEBIT': 3, 'CASH_IN': 4, 'OTHER': 5}
    typ = type_map.get(tx.get('type'), 5)
    X = [[float(tx.get('step', 0)), float(tx.get('amount', 0)), typ]]
    prob = model.predict_proba(X)[0][1]
    return prob
