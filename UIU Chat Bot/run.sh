#!/bin/bash

echo "================================"
echo "   UIU Smart ChatBot Launcher"
echo "================================"
echo ""
echo "Installing dependencies..."
pip install -r requirements.txt
echo ""
echo "Starting the ChatBot..."
echo ""
echo "Open your browser and go to: http://localhost:5000"
echo ""
echo "Admin Login: http://localhost:5000/admin-login"
echo "Username: admin"
echo "Password: 1234"
echo ""
echo "Press Ctrl+C to stop the server"
echo ""
python app.py