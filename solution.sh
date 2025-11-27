#!/bin/sh

echo "Running log analyzer..."
python3 task_runner/analyzer.py
echo "Summary:"
cat summary.json
