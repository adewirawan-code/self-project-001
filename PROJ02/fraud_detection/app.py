from flask import Flask, request, render_template, jsonify, Response
from models.fraud_check import FraudAnalyzer
import csv
from io import StringIO

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def index():
    """Main controller handling both form submission and display"""
    
    # Handle form submission
    if request.method == 'POST':
        # Get username if provided
        username = request.form.get('username', 'anonymous')
        
        # Get checkbox inputs
        inputs = {
            'high_amount': 'high_amount' in request.form,
            'unusual_frequency': 'unusual_frequency' in request.form,
            'high_risk_customer': 'high_risk_customer' in request.form
        }
        
        # Perform analysis
        result = FraudAnalyzer.analyze(inputs, username)
        
        # Handle different output formats
        output_format = request.form.get('output_format', 'html')
        
        if output_format == 'json':
            return jsonify(result)
        elif output_format == 'csv':
            return generate_csv(result)
        
        return render_template('index.html', 
                           factors=FraudAnalyzer.RISK_FACTORS,
                           result=result)
    
    # Initial GET request
    return render_template('index.html', 
                       factors=FraudAnalyzer.RISK_FACTORS)

def generate_csv(data):
    """Generate CSV response from analysis data"""
    # Prepare CSV data
    csv_data = StringIO()
    writer = csv.writer(csv_data)
    
    # Write header
    writer.writerow(['Field', 'Value'])
    
    # Flatten the data structure
    flat_data = {
        'Status': data['status'],
        'Risk Factors': ', '.join(data['risk_factors']),
        'Analysis ID': data['metadata']['analysis_id'],
        'Username': data['metadata']['username'],
        'Timestamp': data['metadata']['timestamp'],
        'Decision Criteria': data['metadata']['decision_criteria']
    }
    
    # Write rows
    for key, value in flat_data.items():
        writer.writerow([key, value])
    
    # Create response
    output = csv_data.getvalue()
    csv_data.close()
    
    return Response(
        output,
        mimetype="text/csv",
        headers={"Content-disposition":
                 "attachment; filename=fraud_analysis_{}.csv".format(
                     data['metadata']['analysis_id'])}
    )

#def create_app():
#	app = Flask(__name__)
	# All your existing routes and setup
#	return app

#app = create_app()

# making it available on different LAN
#if __name__ == '__main__':
#	app.run(host='0.0.0.0', port=5000)
