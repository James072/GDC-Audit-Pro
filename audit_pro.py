#Simple example of an audit script logic

#importing json library(assuming the inventory file is in json format)
import json

def run_audit(inventory_file, live_scan_data):
    """
    Compares the documented porting (inventory)
    against the actual detected hardware (live scan).
    """
    with open(inventory_file, 'r') as file:
        documented = json.load(file)

    discrepancies = []
    for device in documented:
        device_id = device['id']
        expected_port = device['expected_port']

        #Simulate checking the live state
        actual_port = live_scan_data.get(device_id, {})

        if actual_port != expected_port:
            discrepancies.append((device_id, expected_port, actual_port))
    
    return discrepancies