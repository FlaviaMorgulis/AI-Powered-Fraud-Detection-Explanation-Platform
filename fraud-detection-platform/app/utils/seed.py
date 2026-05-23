import csv
from pathlib import Path
from app import create_app, db
from app.models.transaction import Transaction

APP = create_app()
CSV = Path(__file__).resolve().parents[1] / \
    'ml' / 'data' / 'sample_transactions.csv'


def seed():
    with APP.app_context():
        db.create_all()
        added = 0
        with open(CSV, newline='', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for r in reader:
                if Transaction.query.filter_by(transaction_id=r['transaction_id']).first():
                    continue
                tx = Transaction(
                    transaction_id=r['transaction_id'],
                    step=int(r.get('step', 0)),
                    type=r.get('type'),
                    amount=float(r.get('amount', 0.0)),
                    nameOrig=r.get('nameOrig'),
                    nameDest=r.get('nameDest'),
                    isFraud=int(r.get('isFraud', 0))
                )
                db.session.add(tx)
                added += 1
        db.session.commit()
        print(f'Seed complete. Added {added} transactions')


if __name__ == '__main__':
    seed()
