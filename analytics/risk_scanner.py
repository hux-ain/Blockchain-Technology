def analyze_risk_score(transactions):
    if not transactions:
        return 0
    
    risk_points = 0
    total_count = len(transactions)
    
    for tx in transactions:
        try:
            eth_value = int(tx["value"]) / 1000000000000000000
            gas_used = int(tx["gasUsed"])
            
            # High-value transaction check
            if eth_value > 0.8:
                risk_points += 1
            
            # High gas consumption
            if gas_used > 90000:
                risk_points += 1
                
        except Exception:
            pass
    
    calculated_risk = (
        risk_points / (total_count * 2)
    ) * 100
    
    return round(calculated_risk, 2)
