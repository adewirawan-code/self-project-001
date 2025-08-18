# app.py
from flask import Flask, request, render_template, jsonify, Response
from models.fraud_check import FraudAnalyzer
import csv
from io import StringIO
from datetime import datetime

app = Flask(__name__)

# AML Risk Countries (sample - should be expanded)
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
        amount = float(request.form.get('amount', 0))
        country_code = request.form.get('country')
        username = request.form.get('username', 'anonymous')
        
        # Get country info
        country = HIGH_RISK_COUNTRIES.get(country_code, 
                 {'name': 'Unknown', 'risk': 'Medium', 'flag': '🏳️'})
        
        inputs = {
            'high_amount': amount > 10000,  # Example threshold
            'high_risk_country': country['risk'] == 'High',
            'unusual_frequency': 'unusual_frequency' in request.form
        }
        
        result = FraudAnalyzer.analyze(inputs=inputs, username=username, amount=amount, country=country)
        output_format = request.form.get('output_format', 'html')
        
        if output_format == 'json':
            return jsonify(result)
        elif output_format == 'csv':
            return generate_csv(result)
        
        return render_template('index.html', 
                           countries=HIGH_RISK_COUNTRIES,
                           result=result,
                           selected_country=country_code)
    
    return render_template('index.html', 
                       countries=HIGH_RISK_COUNTRIES)

# Function to generate CSV response
def generate_csv(data):
    csv_data = StringIO()
    writer = csv.writer(csv_data)
    writer.writerow(['Field', 'Value'])
    
    flat_data = {
        'Status': data['status'],
        'Amount': f"${data['metadata']['amount']:,.2f}",
        'Country': data['metadata']['country']['name'],
        'Country Risk': data['metadata']['country']['risk'],
        'Risk Factors': ', '.join(data['risk_factors']),
        'Analysis ID': data['metadata']['analysis_id'],
        'Username': data['metadata']['username'],
        'Timestamp': data['metadata']['timestamp'],
        'Decision Criteria': data['metadata']['decision_criteria']
    }
    
    for key, value in flat_data.items():
        writer.writerow([key, value])
    
    output = csv_data.getvalue()
    csv_data.close()
    
    # Create a response with CSV data
    return Response(
        output,
        mimetype="text/csv",
        headers={"Content-disposition":
                f"attachment; filename=fraud_analysis_{data['metadata']['analysis_id']}.csv"}
    )

# Run the Flask application with debug mode
if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
