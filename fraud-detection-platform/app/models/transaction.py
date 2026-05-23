from . import db
from datetime import datetime


class Transaction(db.Model):
    __tablename__ = 'transactions'
    id = db.Column(db.Integer, primary_key=True)
    transaction_id = db.Column(db.String(64), unique=True, nullable=False)
    step = db.Column(db.Integer)
    type = db.Column(db.String(32))
    amount = db.Column(db.Float)
    nameOrig = db.Column(db.String(64))
    nameDest = db.Column(db.String(64))
    isFraud = db.Column(db.Integer, default=0)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    def to_dict(self):
        return {
            'transaction_id': self.transaction_id,
            'step': self.step,
            'type': self.type,
            'amount': self.amount,
            'nameOrig': self.nameOrig,
            'nameDest': self.nameDest,
            'isFraud': self.isFraud
        }
