@echo off
echo Starting Pinterest Pin Generator...
echo.

echo Installing Python dependencies...
pip install -r requirements.txt
echo.

echo Installing Node.js dependencies...
cd frontend
npm install
echo.

echo Starting Flask backend server...
start cmd /k "cd .. && python backend/app.py"
timeout /t 3 /nobreak > nul

echo Starting React frontend server...
start cmd /k "npm start"
echo.

echo Both servers are starting up!
echo Backend: http://localhost:5000
echo Frontend: http://localhost:3000
echo.
echo Press any key to exit...
pause > nul
