def generate_analysis_report(risk, transactions):
    if risk > 65:
        return "HIGH RISK ALERT: Wallet exhibits suspicious large transaction patterns."
    elif risk > 35:
        return "MEDIUM RISK: Some unusual transaction behavior identified in wallet history."
    elif risk > 0:
        return "LOW RISK: Minor atypical activity detected in wallet transactions."
    return "SAFE STATUS: Wallet transactions are clean and normal."
