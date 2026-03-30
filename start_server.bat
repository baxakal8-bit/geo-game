@echo off
echo Starting Geo Game server on http://localhost:8888
echo Press Ctrl+C to stop
start http://localhost:8888
python -m http.server 8888
pause
