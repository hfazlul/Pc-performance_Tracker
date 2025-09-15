import numpy as np
import time
import psutil

print("Creating memory load... Press Ctrl+C to stop")
print("Target: >90% memory usage")

arrays = []
try:
    while True:
        # Allocate ~10 MB at a time
        arrays.append(np.zeros((1250, 1000)))  # ~10 MB
        memory = psutil.virtual_memory()
        print(f"Memory: {memory.percent}% - Allocated: {len(arrays) * 10} MB")
        
        if memory.percent > 90:
            print("✓ High memory achieved! Keeping load for 5 minutes...")
            time.sleep(300)  # Keep load for 5 minutes
            break
            
        time.sleep(1)
        
except KeyboardInterrupt:
    print("Stopped memory load")

# Release memory
del arrays