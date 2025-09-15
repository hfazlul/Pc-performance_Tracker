import joblib
import psutil
import pandas as pd
from data_collector import get_system_data

class FaultPredictor:
    def __init__(self, model_path):
        self.model = joblib.load(model_path)
        # Define the features the model expects
        self.features = ['cpu_percent', 'cpu_freq_current', 'disk_percent', 'disk_read_time', 'disk_write_time']
        
    def get_current_prediction(self):
        """Gets current system data and returns a prediction."""
        current_data = get_system_data()
        if not current_data:
            return None, "Error collecting data"
            
        # Create a DataFrame for the current reading
        current_df = pd.DataFrame([current_data])
        
        # Prepare the features for the model
        available_features = [f for f in self.features if f in current_df.columns]
        X_current = current_df[available_features]
        X_current = X_current.fillna(X_current.mean())
        
        # Make prediction (returns 0 or 1)
        prediction = self.model.predict(X_current)[0]
        # Get probability for a confidence score
        probability = self.model.predict_proba(X_current)[0][1]
        
        # Create a result message
        status = "OK"
        if prediction == 1:
            status = "WARNING: High memory usage predicted!"
            
        result = {
            'prediction': prediction,
            'risk_score': round(probability, 2),
            'status': status,
            'timestamp': current_data['timestamp'],
            'memory_percent': current_data['memory_percent'],
            'memory_available_gb': current_data['memory_available_gb']
        }
        return result

# Example usage
if __name__ == "__main__":
    predictor = FaultPredictor('models/fault_forecaster.pkl')
    result = predictor.get_current_prediction()
    print(result)