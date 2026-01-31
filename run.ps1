# Start the backend server in a new window
Start-Process powershell -ArgumentList "-NoExit", "-Command", "py backend.py"

# Start the frontend server in a new window
Start-Process powershell -ArgumentList "-NoExit", "-Command", "py -m http.server 3000 --directory frontend"

# Wait a moment for servers to start
Start-Sleep -Seconds 3

# Open the frontend in the default browser
Start-Process "http://localhost:3000"
