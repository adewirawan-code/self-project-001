import uuid
from datetime import datetime

class FraudAnalyzer:
    """Core business logic for fraud detection"""
    
    # Constants for risk factors and their display names
    RISK_FACTORS = {
        'high_amount': 'High amount flagged',
        'unusual_frequency': 'Unusual high frequency',
        'high_risk_customer': 'Customer already high-risk'
    }

    @classmethod
    def analyze(cls, inputs, username=""):
        """
        Analyze risk factors and return comprehensive result
        
        Args:
            inputs (dict): Dictionary of risk factors (keys from RISK_FACTORS)
            username (str): Optional username for tracking
            
        Returns:
            dict: Contains status, risk factors, metadata
        """
        # Get list of triggered risk factors
        triggered = [factor for factor in inputs if inputs[factor]]
        
        # Decision logic - can be modified as needed
        fraud_status = 'Potential Fraud' if len(triggered) >= 2 else 'No Fraud Detected'
        
        # Generate unique ID and timestamp
        analysis_id = str(uuid.uuid4())
        timestamp = datetime.now().isoformat()
        
        return {
            'status': fraud_status,
            'risk_factors': [cls.RISK_FACTORS[f] for f in triggered],
            'metadata': {
                'analysis_id': analysis_id,
                'timestamp': timestamp,
                'username': username,
                'decision_criteria': 'Minimum 2 risk factors'
            }
        }
