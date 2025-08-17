# models/fraud_check.py
import uuid
from datetime import datetime

class FraudAnalyzer:
    @classmethod
    def analyze(cls, inputs, username="", amount=0, country=None):
        """Enhanced fraud analysis with transaction context"""
        triggered = []
        
        # Amount check
        if inputs.get('high_amount', False):
            triggered.append(f"High amount (${amount:,.2f})")
        
        # Country risk check
        if country and country.get('risk') == 'High':
            triggered.append(f"High-risk country: {country.get('name', 'Unknown')}")
        
        # Frequency check
        if inputs.get('unusual_frequency', False):
            triggered.append("Unusual transaction frequency")
        
        # Decision logic
        if country and country.get('risk') == 'High':
            status = "CONFIRMED FRAUD - HIGH RISK COUNTRY"
        elif len(triggered) >= 2:
            status = "Potential Fraud"
        elif inputs.get('high_amount') and amount > 50000:
            status = "Suspicious - High Amount"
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
