import uuid
from datetime import datetime
from typing import Dict, Optional, Union

class FraudAnalyzer:
    """Enhanced fraud detection analyzer with transaction context support."""
    
    @classmethod
    def analyze(
        cls,
        inputs: Dict[str, bool],
        username: str = "",
        amount: Optional[float] = None,
        country: Optional[Dict[str, str]] = None
    ) -> Dict[str, Union[str, list, Dict[str, Union[str, float, Dict]]]]:
        """
        Analyze transaction for fraud risk with comprehensive context.
        
        Args:
            inputs: Dictionary of risk flags (e.g., {'high_amount': True})
            username: Identifier for the user submitting the transaction
            amount: Transaction amount in USD
            country: Dictionary with country details including risk level
            
        Returns:
            Dictionary containing:
            - status: Fraud determination
            - risk_factors: List of triggered risk factors
            - metadata: Analysis details
        """
        # Validate required parameters
        if amount is None:
            raise ValueError("Transaction amount must be provided")
        
        if not isinstance(inputs, dict):
            raise TypeError("Inputs must be a dictionary")
            
        # Initialize risk factors
        triggered_risks = []
        
        # Amount-based risk
        if inputs.get('high_amount', False):
            triggered_risks.append(f"High amount (${amount:,.2f})")
        
        # Country-based risk
        if country and country.get('risk') == 'High':
            country_name = country.get('name', 'Unknown')
            triggered_risks.append(f"High-risk country: {country_name}")
        
        # Frequency-based risk
        if inputs.get('unusual_frequency', False):
            triggered_risks.append("Unusual transaction frequency")
        
        # Decision logic
        status = cls._determine_status(triggered_risks, country, amount)
        
        return {
            'status': status,
            'risk_factors': triggered_risks,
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
    def _determine_status(
        cls,
        risks: list,
        country: Optional[Dict[str, str]],
        amount: float
    ) -> str:
        """Determine fraud status based on risk factors."""
        if country and country.get('risk') == 'High':
            return "CONFIRMED FRAUD - HIGH RISK COUNTRY"
        if len(risks) >= 2:
            return "Potential Fraud"
        if amount > 50000:  # Custom threshold
            return "Suspicious - High Amount"
        return "No Fraud Detected"
    
    @classmethod
    def _get_decision_criteria(
        cls,
        inputs: Dict[str, bool],
        status: str
    ) -> str:
        """Generate human-readable decision explanation."""
        if "CONFIRMED" in status:
            return "Automatic flag for high-risk jurisdictions"
        
        criteria = []
        if inputs.get('high_amount'):
            criteria.append("Amount threshold exceeded")
        if inputs.get('unusual_frequency'):
            criteria.append("Unusual transaction frequency")
        
        return " + ".join(criteria) if criteria else "No risk factors detected"
