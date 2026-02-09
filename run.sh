#!/bin/bash
# Network Monitor Launch Script

echo "Starting Network Monitor..."
echo "Note: For full connection details, you may need to run with sudo"
echo ""

# Check if dependencies are installed
python3 -c "import PyQt5, psutil" 2>/dev/null
if [ $? -ne 0 ]; then
    echo "Installing dependencies..."
    pip3 install -r requirements.txt
fi

# Launch the application
python3 main.py
