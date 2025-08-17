# Simulated Chain-of-Thought for Fraud Detection
transaction = {
    "amount": 12000,
    "country": "Indonesia",
    "frequency": 5,   # times/day
    "customer_risk": "high"
}

def fraud_detection_reasoning(tx):
    steps = []
    
    # Step 1: Check transaction size
    if tx["amount"] > 10000:
        steps.append("High amount flagged.")
    
    # Step 2: Check frequency
    if tx["frequency"] > 3:
        steps.append("Unusual high frequency.")
    
    # Step 3: Check customer profile
    if tx["customer_risk"] == "high":
        steps.append("Customer already high-risk.")
    
    # Step 4: Combine signals
    if len(steps) >= 2:
        result = "Potential Fraud"
    else:
        result = "Normal Transaction"
    
    return {"reasoning": steps, "final_decision": result}

print(fraud_detection_reasoning(transaction))
