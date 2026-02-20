import json
import requests
import time

CLOUD_API = "http://localhost:5050/api/v1/cloud/instances"
CMDB_API  = "http://localhost:5050/api/v1/cmdb/vms"

def fetch_data(url):
    """
    TODO: This function is slow and unresilient.
    1. It does not handle pagination (only fetches page 1).
    2. It crashes if the server returns a 500 error.
    3. It runs sequentially, taking too long due to API latency.
    """
    print(f"Fetching {url}...")
    response = requests.get(url)
    response.raise_for_status() # Will crash on random 500s
    data = response.json()
    
    # Bug: Only returning the first page's array
    if 'instances' in data:
        return data['instances']
    elif 'virtual_machines' in data:
        return data['virtual_machines']
    return []

def normalize_cloud_tags(tags_array):
    """
    TODO: Convert AWS style [{"Key": "Env", "Value": "Prod"}] 
    to dict {"Env": "Prod"}
    """
    pass

def reconcile(cloud_instances, cmdb_vms):
    report = {
        "missing_in_cmdb": [],
        "missing_in_cloud": [],
        "discrepancies": []
    }

    # TODO: Implement the Acme Corp Business Rules here.
    # 1. Handle "Terminated" exclusion rule first.
    # 2. Match instances using instance_id <-> vm_id.
    # 3. Check for Region exclusions for tags (us-test-1).
    # 4. Compare normalized tags to CMDB metadata.
    # 5. Compare memory (MB to GB conversion).
    # 6. ENFORCEMENT: Output keys must be strictly lowercase snake_case.

    # Example buggy logic to be fixed by candidate:
    for c_inst in cloud_instances:
        found = False
        for v_inst in cmdb_vms:
            if c_inst.get('instance_id') == v_inst.get('vm_id'):
                found = True
                break
        if not found:
            report['missing_in_cmdb'].append(c_inst.get('instance_id'))

    return report

if __name__ == "__main__":
    start_time = time.time()
    
    # 1. Fetch data (CANDIDATE MUST OPTIMIZE THIS TO BEAT THE TIMEOUT)
    cloud_data = fetch_data(CLOUD_API)
    cmdb_data = fetch_data(CMDB_API)
    
    # 2. Reconcile
    report = reconcile(cloud_data, cmdb_data)
    
    end_time = time.time()
    execution_time = end_time - start_time
    
    print(json.dumps(report, indent=2))
    print(f"\nExecution Time: {execution_time:.2f} seconds")
    
    # Assertions for candidate to pass
    if execution_time > 2.5:
        print("FAIL: Execution took too long. You must implement concurrency and pagination efficiently.")
        
    # assert len(report['missing_in_cmdb']) == 0, "Should have 0 instances missing in CMDB (terminated should be ignored)."
    # assert len(report['missing_in_cloud']) == 1, "Should find the orphaned server missing in cloud."
    # assert len(report['discrepancies']) > 0, "Should find memory and tag mismatches."
