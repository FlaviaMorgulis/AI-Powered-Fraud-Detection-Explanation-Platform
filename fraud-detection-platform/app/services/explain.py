def rule_based_explain(tx, prob):
    reasons = []
    amount = float(tx.get('amount', 0))
    step = int(tx.get('step', 0))
    nameOrig = tx.get('nameOrig', '')
    nameDest = tx.get('nameDest', '')

    # Rule: unusually high amount
    if amount > 1000:
        reasons.append('amount was unusually high')
    # Rule: new destination (simple heuristic: different id pattern)
    if nameOrig[:1] != nameDest[:1]:
        reasons.append('destination is unusual for this user')
    # Rule: odd hour (steps map to hours modulo 24)
    hour = (step % 24)
    if hour < 6 or hour > 22:
        reasons.append('transaction occurred at an unusual hour')
    # Rule: model probability
    if prob > 0.75:
        reasons.append('model indicates high fraud probability')

    if not reasons:
        return 'No strong signals found; transaction appears normal.'
    return 'This transaction was flagged because the ' + ', '.join(reasons) + '.'
