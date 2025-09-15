import psutil
import pandas as pd
import time
from datetime import datetime
import os

# File path for the log
LOG_FILE = os.path.join('data', 'system_log.csv')

def get_system_data():
    """Collects relevant system sensor data."""
    try:
        # Get CPU metrics
        cpu_percent = psutil.cpu_percent(interval=1)
        cpu_freq = psutil.cpu_freq()
        cpu_freq_current = cpu_freq.current if cpu_freq else None
        
        # Get memory metrics
        memory = psutil.virtual_memory()
        memory_percent = memory.percent
        memory_available = memory.available / (1024 * 1024 * 1024)  # Convert to GB
        
        # Get disk metrics
        disk = psutil.disk_usage('/')
        disk_percent = disk.percent
        disk_io = psutil.disk_io_counters()
        disk_read_time = disk_io.read_time if disk_io else 0
        disk_write_time = disk_io.write_time if disk_io else 0
        
        # Get a timestamp
        timestamp = datetime.now().isoformat()
        
        # Return all data as a dictionary
        return {
            'timestamp': timestamp,
            'cpu_percent': cpu_percent,
            'cpu_freq_current': cpu_freq_current,
            'memory_percent': memory_percent,
            'memory_available_gb': round(memory_available, 2),
            'disk_percent': disk_percent,
            'disk_read_time': disk_read_time,
            'disk_write_time': disk_write_time
        }
    except Exception as e:
        print(f"Error collecting data: {e}")
        return None

def main():
    """Main function to run the data collector."""
    print("Starting data collector...")
    print("Predicting: High Memory Usage (>= 90%)")
    
    # Create the data directory if it doesn't exist
    os.makedirs('data', exist_ok=True)
    
    # Check if log file exists to write headers
    write_header = not os.path.exists(LOG_FILE)
    
    while True:
        data = get_system_data()
        if data:
            df = pd.DataFrame([data])
            # Append to the CSV, writing headers only if the file is new
            df.to_csv(LOG_FILE, mode='a', header=write_header, index=False)
            write_header = False # After first write, don't write header again
            print(f"Data logged - Memory: {data['memory_percent']}%")
        
        # Wait for 60 seconds (1 minute) before next collection
        time.sleep(60)

if __name__ == "__main__":
    main()