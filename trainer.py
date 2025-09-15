import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score
import joblib
import os

# Load the logged data
LOG_FILE = os.path.join('data', 'system_log.csv')

# Check if file exists and has data
if not os.path.exists(LOG_FILE):
    print("Error: No data file found. Run data_collector.py first to collect data.")
    exit()

df = pd.read_csv(LOG_FILE)

# Check if we have the memory_percent column
if 'memory_percent' not in df.columns:
    print("Error: Memory data not found.")
    print("Available columns:", list(df.columns))
    exit()

print(f"Total rows: {len(df)}")
print(f"Current memory usage range: {df['memory_percent'].min():.1f}% - {df['memory_percent'].max():.1f}%")

# Create a binary label: 1 if memory usage is critically high (>= 90%), else 0
df['fault_risk'] = (df['memory_percent'] >= 90).astype(int)

print(f"Number of high-memory events: {df['fault_risk'].sum()}")

# If no high-memory events, we can't train a proper model
if df['fault_risk'].sum() < 2:
    print("Not enough high-memory events to train a model.")
    print("The model needs to see both normal and high-memory scenarios.")
    print("Please run memory-intensive applications to generate data.")
    exit()

# Define features (X) and target (y)
features = ['cpu_percent', 'cpu_freq_current', 'disk_percent', 'disk_read_time', 'disk_write_time']
# Only use features that actually exist in our data
available_features = [f for f in features if f in df.columns]
print("Using features:", available_features)

X = df[available_features]
y = df['fault_risk']

# Handle missing feature values by filling with the column mean
X = X.fillna(X.mean())

# Split the data
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Create and train the model
model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

# Make predictions and evaluate
y_pred = model.predict(X_test)
accuracy = accuracy_score(y_test, y_pred)
print(f"Model trained with accuracy: {accuracy:.2f}")

# Save the model to a file
os.makedirs('models', exist_ok=True)
MODEL_PATH = os.path.join('models', 'fault_forecaster.pkl')
joblib.dump(model, MODEL_PATH)
print(f"Model saved to {MODEL_PATH}")

# Print feature importance for insight
print("\nFeature Importance:")
for feat, importance in zip(available_features, model.feature_importances_):
    print(f"  {feat}: {importance:.3f}")

print("\nTraining completed successfully! Now you can run app.py")