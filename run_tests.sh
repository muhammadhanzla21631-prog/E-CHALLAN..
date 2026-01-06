#!/bin/bash
# Script to run unit tests and generate PDF report using the virtual environment

if [ -d "venv" ]; then
    echo "Using virtual environment: venv"
    ./venv/bin/python3 generate_unit_test_report.py
elif [ -d "env" ]; then
    echo "Using virtual environment: env"
    ./env/bin/python3 generate_unit_test_report.py
elif [ -d ".venv2" ]; then
    echo "Using virtual environment: .venv2"
    ./.venv2/bin/python3 generate_unit_test_report.py
else
    echo "No virtual environment found. Attempting with system python..."
    python3 generate_unit_test_report.py
fi
