from flask import Flask, request, render_template, jsonify, Response, abort
from models.fraud_check2 import FraudAnalyzer
import csv
from io import StringIO
from datetime import datetime

app = Flask(__name__)

# AML Risk Countries
HIGH_RISK_COUNTRIES = {
    'IR': {'name': 'Iran', 'risk': 'High', 'flag': '🇮🇷'},
    'KP': {'name': 'North Korea', 'risk': 'High', 'flag': '🇰🇵'},
    'SY': {'name': 'Syria', 'risk': 'High', 'flag': '🇸🇾'},
    'US': {'name': 'United States', 'risk': 'Low', 'flag': '🇺🇸'},
    'GB': {'name': 'United Kingdom', 'risk': 'Low', 'flag': '🇬🇧'}
}

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        # Step 3: Input Validation
        try:
            # Required fields
            username = request.form.get('username', '').strip()
            if not username:
                return abort(400, "Username is required")
            
            amount_str = request.form.get('amount', '').strip()
            if not amount_str:
                return abort(400, "Amount is required")
            
            try:
                amount = float(amount_str)
                if amount < 0:
                    return abort(400, "Amount must be positive")
            except ValueError:
                return abort(400, "Invalid amount format")
            
            country_code = request.form.get('country', '').strip()
            if not country_code:
                return abort(400, "Country selection is required")
            
            country = HIGH_RISK_COUNTRIES.get(country_code)
            if not country:
                return abort(400, "Invalid country selected")
            
            # Optional field
            unusual_frequency = 'unusual_frequency' in request.form
            
            # Prepare inputs
            inputs = {
                'high_amount': amount > 10000,  # Threshold example
                'unusual_frequency': unusual_frequency
            }
            
            # Analysis
            result = FraudAnalyzer.analyze(
                inputs=inputs,
                username=username,
                amount=amount,
                country=country
            )
            
            # Output formatting
            output_format = request.form.get('output_format', 'html')
            if output_format == 'json':
                return jsonify(result)
            elif output_format == 'csv':
                return generate_csv(result)
            
            return render_template('index.html', 
                               countries=HIGH_RISK_COUNTRIES,
                               result=result,
                               selected_country=country_code)
            
        except Exception as e:
            app.logger.error(f"Error processing request: {str(e)}")
            return abort(500, "Internal server error")
    
    # GET request
    return render_template('index.html', 
                       countries=HIGH_RISK_COUNTRIES)

# Function to generate CSV response
def generate_csv(data):
    """Generate CSV response from analysis data"""
    csv_data = StringIO()
    writer = csv.writer(csv_data)
    
    # Header
    writer.writerow(['Field', 'Value'])
    
    # Flatten data
    rows = [
        ['Status', data['status']],
        ['Amount', f"${data['metadata']['amount']:,.2f}"],
        ['Country', data['metadata']['country']['name']],
        ['Country Risk', data['metadata']['country']['risk']],
        ['Risk Factors', '; '.join(data['risk_factors'])],
        ['Analysis ID', data['metadata']['analysis_id']],
        ['Username', data['metadata']['username']],
        ['Timestamp', data['metadata']['timestamp']]
    ]
    
    # Add risk country flags
    writer.writerows(rows)
    output = csv_data.getvalue()
    csv_data.close()
    
    # Create a response with CSV data
    return Response(
        output,
        mimetype="text/csv",
        headers={"Content-disposition": 
                f"attachment; filename=fraud_analysis_{data['metadata']['analysis_id']}.csv"}
    )

<<<<<<< HEAD
# Run the Flask application with debug mode
=======
# Run the app
>>>>>>> 37839a2fcc8ebfaced0a2ee893d70e6e3c1ba312
if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
