import pandas as pd
import json
import sys

"""
Performs a high-performance audit of Data Center porting.
Uses Pandas for O(N) merge performance and robust error handling.
"""
def run_production_audit(inventory_path, scan_path):
    #wrap the reading process to catch missing files or malformed JSON
    try:
        print(f"Loading inventory from {inventory_path}...")
        df_inventory = pd.read_json(inventory_path)

        print(f"Loading live scan data from {scan_path}...")
        df_scan = pd.read_json(scan_path)

        #perform a 'left' join to ensure every item in the inventory is checked.
        merged_df = pd.merge(df_inventory, df_scan, on='id', how='left')

        #identify mismatches without using a loop
        discrepancies = merged_df[merged_df['expected_port'] != merged_df['actual_port']]

        return discrepancies
    except FileNotFoundError:
        print(f"CRITICAL ERROR: Could not find one of the required files.")
        return None
    except ValueError:
        print(f"CRITICAL ERROR: Files are not in a valid JSON format.")
        return None
    except Exception as e:
        print(f"An unexpected error occurred: {e}")
        return None
    
if __name__ == "__main__":
    audit_results = run_production_audit('inventory.json', 'live_scan.json')

    if audit_results is not None and not audit_results.empty:
        print(f"Audit complete: {len(audit_results)} discrepancies found.")

        audit_results.to_csv('audit_results.csv', index=False)
    else:
        print("Audit complete: No discrepancies found. Fleet is healthy!")
