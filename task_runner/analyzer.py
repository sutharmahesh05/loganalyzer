import os
import json

LOG_FOLDER = "logs"

# Make sure logs folder exists
if not os.path.exists(LOG_FOLDER):
    raise Exception(f"{LOG_FOLDER} folder not found!")

for filename in os.listdir(LOG_FOLDER):
    if not filename.endswith(".log"):
        continue

    with open(os.path.join(LOG_FOLDER, filename)) as f:
        lines = f.readlines()

    summary = {
        "ERROR": sum(1 for l in lines if "ERROR" in l),
        "WARNING": sum(1 for l in lines if "WARNING" in l),
        "INFO": sum(1 for l in lines if "INFO" in l)
    }

    # Save per-log summary
    out_file = f"summary_{filename}.json"
    with open(out_file, "w") as out:
        json.dump(summary, out, indent=2)

    print(f"{filename} summary saved to {out_file}")
