import time

def plc_control(input_signal):
    """Simulate PLC control logic."""
    if input_signal == "start":
        return "Motor started"
    elif input_signal == "stop":
        return "Motor stopped"
    else:
        return "Invalid command"

def main():
    print("Starting PLC Simulation...")
    commands = ["start", "stop", "invalid"]
    try:
        for command in commands:
            action = plc_control(command)
            print(f"Command: {command} | Action: {action}")
            time.sleep(1)
    except KeyboardInterrupt:
        print("Simulation stopped.")

if __name__ == "__main__":
    main()