# models/fraud_check.py
import uuid
from datetime import datetime

class FraudAnalyzer:
    @classmethod
    def analyze(cls, inputs, username="", amount=None, country=None):
    """Analyze fraud risk with transaction context.
    
    Args:
        inputs (dict): Risk factor flags (e.g., {'high_amount': True})
        username (str): Optional user identifier
        amount (float): Transaction amount (required for amount checks)
        country (dict): Country data with risk level (e.g., {'name': 'Iran', 'risk': 'High'})
    
    Returns:
        dict: Analysis result with status, risk factors, and metadata
    """
    if amount is None:
        raise ValueError("Amount must be provided")
    
    triggered = []
    if inputs.get('high_amount'):
        triggered.append(f"High amount (${amount:,.2f})")
    if country and country.get('risk') == 'High':
        triggered.append(f"High-risk country: {country.get('name')}")
    
    # Decision logic
    if country and country.get('risk') == 'High':
        status = "CONFIRMED FRAUD - HIGH RISK COUNTRY"
    elif len(triggered) >= 2:
        status = "Potential Fraud"
    else:
        status = "No Fraud Detected"
    
    return {
        'status': status,
        'risk_factors': triggered,
        'metadata': {
            'analysis_id': str(uuid.uuid4()),
            'timestamp': datetime.now().isoformat(),
            'username': username,
            'amount': amount,
            'country': country or {},
            'decision_criteria': cls._get_decision_criteria(inputs, status)
        }
    } 
 
    @classmethod
    def _get_decision_criteria(cls, inputs, status):
        if status == "CONFIRMED FRAUD - HIGH RISK COUNTRY":
            return "Automatic flag for high-risk jurisdictions"
        criteria = []
        if inputs['high_amount']:
            criteria.append("Amount threshold exceeded")
        if inputs['high_risk_country']:
            criteria.append("High-risk country")
        if inputs['unusual_frequency']:
            criteria.append("Unusual transaction frequency")
        return " + ".join(criteria) if criteria else "No risk factors detected"
