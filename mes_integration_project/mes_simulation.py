import time
import random

def collect_data():
    """Simulate data collection from production equipment."""
    return random.randint(0, 100)

def monitor_process(data):
    """Simulate process monitoring."""
    if data > 80:
        return "High production rate"
    elif data < 20:
        return "Low production rate"
    else:
        return "Normal production rate"

def main():
    print("Starting MES Simulation...")
    try:
        while True:
            data = collect_data()
            status = monitor_process(data)
            print(f"Production Data: {data} | Status: {status}")
            time.sleep(1)
    except KeyboardInterrupt:
        print("Simulation stopped.")

if __name__ == "__main__":
    main()