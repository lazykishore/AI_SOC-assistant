import json
import os

def load_security_alerts(filepath):
    """
    Safely loads and parses security alerts from a specified JSON file path.
    """
    if not os.path.exists(filepath):
        print(f"❌ Error: The file '{filepath}' does not exist.")
        return []
    
    try:
        # FIXED LINE HERE: Changed 'file' to 'r'
        with open(filepath, 'r', encoding='utf-8') as file:
            alerts = json.load(file)
            print(f"✅ Success: Successfully loaded {len(alerts)} alerts from raw dataset.")
            return alerts
    except json.JSONDecodeError:
        print("❌ Error: The data file contains invalid JSON formatting.")
        return []
    except Exception as e:
        print(f"❌ Unexpected Error: {e}")
        return []

def display_alert_summary(alert):
    """
    Prints a clean, readable summary of a specific log entry to the terminal.
    """
    print("-" * 50)
    print(f"Alert ID:    {alert.get('alert_id')}")
    print(f"Source:      {alert.get('event_source')}")
    print(f"Description: {alert.get('description')}")
    print(f"Target User: {alert.get('user')}")
    print("-" * 50)

# Quick self-test loop to verify the parser works on its own
if __name__ == "__main__":
    # Point to your raw data path (looking back one folder, then into data)
    data_path = os.path.join("..", "data", "alerts.json")
    
    # Run the function
    all_alerts = load_security_alerts(data_path)
    
    # Display the first alert as a test
    if all_alerts:
        print("\nTesting summary view for the first alert item:")
        display_alert_summary(all_alerts[0])