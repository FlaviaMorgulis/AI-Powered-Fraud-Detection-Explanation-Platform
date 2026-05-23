from flask import Blueprint, request, jsonify, current_app
from ..models.transaction import Transaction
from .. import db
import joblib
import os
from ..services.explain import rule_based_explain

api_bp = Blueprint('api', __name__)


@api_bp.route('/health', methods=['GET'])
def health():
    return jsonify({'status': 'ok'})


@api_bp.route('/transactions', methods=['GET'])
def get_transactions():
    # Return sample transactions from DB if available
    txs = Transaction.query.order_by(
        Transaction.created_at.desc()).limit(100).all()
    if not txs:
        return jsonify({'transactions': []})
    return jsonify({'transactions': [t.to_dict() for t in txs]})


@api_bp.route('/predict', methods=['POST'])
def predict():
    data = request.get_json() or {}
    required = ['transaction_id', 'step',
                'type', 'amount', 'nameOrig', 'nameDest']
    if not all(k in data for k in required):
        return jsonify({'error': 'missing fields'}), 400

    model_path = current_app.config.get('MODEL_PATH')
    if not os.path.exists(model_path):
        return jsonify({'error': 'model not found. Please run training.'}), 500

    model = joblib.load(model_path)

    # Simple feature vector: step, amount, type (one-hot small mapping)
    type_map = {'PAYMENT': 0, 'TRANSFER': 1, 'CASH_OUT': 2,
                'DEBIT': 3, 'CASH_IN': 4, 'OTHER': 5}
    t = data
    typ = type_map.get(t['type'], 5)
    X = [[float(t['step']), float(t['amount']), typ]]
    prob = model.predict_proba(X)[0][1]
    pred = 'Fraud' if prob >= 0.5 else 'Legit'
    explanation = rule_based_explain(t, prob)

    return jsonify({
        'transaction_id': t['transaction_id'],
        'fraud_probability': round(float(prob), 4),
        'prediction': pred,
        'explanation': explanation
    })
