import time

def erp_data_flow(production_data):
    """Simulate data flow between production and business operations."""
    if production_data > 70:
        return "Increase inventory"
    elif production_data < 30:
        return "Decrease inventory"
    else:
        return "Maintain inventory level"

def main():
    print("Starting ERP Simulation...")
    production_data_samples = [85, 45, 20, 60, 75]
    try:
        for data in production_data_samples:
            decision = erp_data_flow(data)
            print(f"Production Data: {data} | Decision: {decision}")
            time.sleep(1)
    except KeyboardInterrupt:
        print("Simulation stopped.")

if __name__ == "__main__":
    main()