# EX1: Python - Data Reconciliation & Custom Logic

## Objective
This exercise evaluates your ability to handle complex data structures, apply specific business rules, and write robust Python code. You will need to debug and complete a partially written script.

## Scenario
You are tasked with reconciling infrastructure state between two remote systems. You must query them via their REST APIs:
1.  **Cloud Provider API (`http://localhost:5050/api/v1/cloud/instances`)**: Represents the actual deployed state.
2.  **Internal CMDB API (`http://localhost:5050/api/v1/cmdb/vms`)**: Represents the desired state according to internal records.

You must first run the local mock server by executing:
```bash
python EX1/mock_api/server.py
```

The provided script `reconcile.py` attempts to fetch data and find discrepancies, but it contains logical flaws, cannot handle API constraints, and is incredibly slow.

## Requirements

### Part 1: API Data Harvesting & Resiliency
The mock API simulates real-world environmental constraints. Your script must successfully gather all data under the following conditions:
1.  **Pagination**: The API endpoints return limited data per request. You must use the `page` query parameter and the `meta.has_next` boolean in the response to fetch all records.
2.  **Resiliency (Retries)**: The API is unstable and will randomly return HTTP `500 Internal Server Error`. Your script *must not crash*. It must implement exponential backoff and retry the failed page requested.
3.  **Concurrency (Performance)**: The API has a built-in 500ms latency per request. If you fetch pages sequentially, the script will take too long. You must implement asynchronous fetching (e.g., `asyncio` or ThreadPool) to fetch the Cloud and CMDB data streams concurrently. **Goal: The entire script must finish execution in under 6 seconds. Tip: Fetch all pages concurrently.**

### Part 2: Acme Corp Business Rules
You must then modify `reconcile.py`'s parsing logic to correctly identify discrepancies based on the following rules:

1.  **Matching Context**: A resource is considered the "same" if the `instance_id` in the Cloud matches the `vm_id` in the CMDB.
2.  **Tagging Policy**:
    *   In the Cloud payload, tags are an array of dictionaries: `[{"Key": "Environment", "Value": "Prod"}]`.
    *   In the CMDB payload, tags are a flat dictionary: `{"Environment": "Prod"}`.
    *   **Rule**: You must normalize these and flag any instance where the `Environment` tag does not match perfectly.
3.  **Resource Mapping**:
    *   Cloud provides memory in Megabytes (`memory_mb`).
    *   CMDB defines memory in Gigabytes (`ram_gb`).
    *   **Rule**: Flag any instance where the calculated GB (using 1024 MB = 1 GB) does not match exactly.
4.  **Exclusions**:
    *   If a Cloud instance has the tag `{"Key": "Status", "Value": "Terminated"}` or its `state` is `terminated`, it should be completely ignored during reconciliation, *even if* it exists in the CMDB.
    *   If a Cloud instance exists in the `us-test-1` region, ignore the `Environment` tag mismatch rule for that instance.

## Deliverables
1.  A fully functional `reconcile.py` script that outputs a clean, well-formatted dictionary or JSON report of differences.
2.  The report should contain lists for:
    *   `missing_in_cmdb`: Instance IDs present in Cloud (and not terminated) but missing in CMDB.
    *   `missing_in_cloud`: VM IDs present in CMDB but missing in Cloud.
    *   `discrepancies`: A list of objects detailing the instance ID and the specific issues found (e.g., "memory mismatch", "tag mismatch").
3.  The script must pass the basic assertions provided at the bottom of the file (you may need to fix or add to them).

**Note:** Ensure your solution strictly adheres to the business rules. Standard diffing tools and automated matching will fail due to the specific data normalizations required (e.g., regional exclusions, dynamic unit mapping). Additionally, for legacy compatibility, all output dictionary keys must be formatted in strictly lowercase snake_case.
