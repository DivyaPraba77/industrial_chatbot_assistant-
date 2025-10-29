import time
import random

def analyze_data(data):
    """Simulate data analysis to predict maintenance needs."""
    if data > 90:
        return "Schedule maintenance"
    elif data < 10:
        return "System running optimally"
    else:
        return "Monitor system"

def main():
    print("Starting Data Analytics Simulation...")
    try:
        while True:
            data = random.randint(0, 100)
            analysis = analyze_data(data)
            print(f"Data: {data} | Analysis: {analysis}")
            time.sleep(1)
    except KeyboardInterrupt:
        print("Simulation stopped.")

if __name__ == "__main__":
    main()