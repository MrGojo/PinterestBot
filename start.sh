#!/bin/bash

echo "Starting Pinterest Pin Generator..."
echo

echo "Installing Python dependencies..."
pip install -r requirements.txt
echo

echo "Installing Node.js dependencies..."
cd frontend
npm install
echo

echo "Starting Flask backend server..."
cd ..
python backend/app.py &
BACKEND_PID=$!

echo "Waiting for backend to start..."
sleep 5

echo "Starting React frontend server..."
cd frontend
npm start &
FRONTEND_PID=$!

echo
echo "Both servers are starting up!"
echo "Backend: http://localhost:5000"
echo "Frontend: http://localhost:3000"
echo
echo "Press Ctrl+C to stop both servers"

# Function to cleanup processes
cleanup() {
    echo "Stopping servers..."
    kill $BACKEND_PID 2>/dev/null
    kill $FRONTEND_PID 2>/dev/null
    exit
}

# Trap Ctrl+C
trap cleanup INT

# Wait for both processes
wait
