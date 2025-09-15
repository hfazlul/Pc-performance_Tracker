from flask import Flask, render_template, jsonify
from predictor import FaultPredictor
import os

app = Flask(__name__)

# Initialize the predictor
MODEL_PATH = os.path.join('models', 'fault_forecaster.pkl')
predictor = FaultPredictor(MODEL_PATH)

@app.route('/')
def index():
    """Main dashboard page."""
    # Get the latest prediction
    prediction_result = predictor.get_current_prediction()
    return render_template('dashboard.html', result=prediction_result)

@app.route('/api/status')
def api_status():
    """API endpoint to get current status (for potential future use)."""
    prediction_result = predictor.get_current_prediction()
    return jsonify(prediction_result)

if __name__ == '__main__':
    # Create a templates folder for the HTML file
    os.makedirs('templates', exist_ok=True)
    app.run(debug=True, host='0.0.0.0', port=5000)