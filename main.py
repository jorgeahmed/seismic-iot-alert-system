import random
import time
from datetime import datetime

class SeismicSensor:
    def __init__(self, sensor_id, location):
        self.sensor_id = sensor_id
        self.location = location
        self.is_active = True

    def stream_data(self, duration_sec=10):
        """
        Simulates streaming accelerometer data (G-force).
        Random noise represents normal ground vibration.
        """
        print(f"[SENSOR {self.sensor_id}] Connecting to cloud... OK")
        start_time = time.time()
        
        while time.time() - start_time < duration_sec:
            # Simulate normal vibration (noise)
            g_force = random.uniform(-0.05, 0.05)
            
            # Random chance of seismic event (P-Wave)
            if random.random() < 0.05: 
                g_force = random.uniform(2.5, 6.0) # Earthquake!
            
            yield g_force
            time.sleep(0.1)

class AlertSystem:
    def process_stream(self, data_generator):
        print("[AI] Monitoring seismic activity...")
        
        for reading in data_generator:
            if abs(reading) > 2.0:
                self.trigger_alert(reading)
                break # Stop simulation on alert
            else:
                # print(f"Normal: {reading:.4f}g") # Verbose
                pass

    def trigger_alert(self, magnitude):
        print("\n" + "!"*40)
        print(f"[CRITICAL ALERT] SEISMIC EVENT DETECTED")
        print(f"MAGNITUDE ESTIMATE: {magnitude:.2f}g")
        print(f"TIMESTAMP: {datetime.now()}")
        print(f"ACTION: Triggering shutdown protocols for elevators/gas.")
        print("!"*40 + "\n")

if __name__ == "__main__":
    sensor = SeismicSensor("MX-CDMX-001", "Reforma Tower")
    system = AlertSystem()
    
    stream = sensor.stream_data()
    system.process_stream(stream)
