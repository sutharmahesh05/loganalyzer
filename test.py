import json
import os

# Expected results for each log file
expected_results = {
   
    "log1.log": {"INFO": 2, "WARNING": 2, "ERROR": 2},
    "log2.log": {"INFO": 3, "WARNING": 2, "ERROR": 3},
    "log3.log": {"INFO": 2, "WARNING": 1, "ERROR": 2},


}

print("\n=== Log Analyzer Test Results ===\n")

for log_file in expected_results:
    summary_file = f"summary_{log_file}.json"
    if not os.path.exists(summary_file):
        print(f"{log_file} -> Summary not found! FAIL")
        continue

    with open(summary_file) as f:
        actual = json.load(f)

    expected = expected_results[log_file]
    result = "PASS" if actual == expected else "FAIL"
    print(f"{log_file} -> Expected: {expected}, Actual: {actual}, Result: {result}")
