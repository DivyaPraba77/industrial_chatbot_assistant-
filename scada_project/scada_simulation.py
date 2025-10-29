import time
import random

def acquire_data():
    """Simulate data acquisition from sensors."""
    return random.uniform(20.0, 100.0)

def control_logic(data):
    """Simulate control logic for actuators."""
    if data > 75.0:
        return "Activate cooling system"
    elif data < 25.0:
        return "Activate heating system"
    else:
        return "System stable"

def main():
    print("Starting SCADA System Simulation...")
    try:
        while True:
            data = acquire_data()
            action = control_logic(data)
            print(f"Sensor Data: {data:.2f} | Action: {action}")
            time.sleep(1)
    except KeyboardInterrupt:
        print("Simulation stopped.")

if __name__ == "__main__":
    main()