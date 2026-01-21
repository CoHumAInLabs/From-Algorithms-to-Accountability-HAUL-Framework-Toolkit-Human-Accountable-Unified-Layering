#!/bin/bash

# A2A Framework Toolkit Launcher Script

echo "=================================="
echo "A2A Framework Exploration Toolkit"
echo "=================================="
echo ""

# Check if Python is installed
if ! command -v python3 &> /dev/null
then
    echo "Error: Python 3 is not installed."
    echo "Please install Python 3.8 or higher and try again."
    exit 1
fi

echo "Python version:"
python3 --version
echo ""

# Check if pip is installed
if ! command -v pip3 &> /dev/null
then
    echo "Error: pip is not installed."
    echo "Please install pip and try again."
    exit 1
fi

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv venv
    echo "Virtual environment created."
    echo ""
fi

# Activate virtual environment
echo "Activating virtual environment..."
source venv/bin/activate

# Install/update dependencies
echo "Installing dependencies..."
pip install -q --upgrade pip
pip install -q -r requirements.txt

echo ""
echo "Dependencies installed successfully."
echo ""

# Launch Streamlit
echo "Starting A2A Framework Toolkit..."
echo "The toolkit will open in your browser at http://localhost:8501"
echo ""
echo "Press Ctrl+C to stop the toolkit."
echo ""

streamlit run app.py

# Deactivate virtual environment on exit
deactivate
