@echo off
title SR Store - Complete Startup
color 0E
echo ========================================
echo        SR Store Complete Startup
echo ========================================
echo.
echo This will start both servers needed for SR Store:
echo 1. API Server (Flask) - Port 5000
echo 2. Website Server (Files) - Port 8000
echo.
echo Your browser will automatically open to the website.
echo.
pause

echo Starting API Server...
start "SR Store API" start_server.bat

echo Waiting for API server to start...
timeout /t 3 /nobreak > nul

echo Starting Website Server...
start "SR Store Website" start_website.bat

echo.
echo ========================================
echo Both servers are starting up!
echo.
echo API Server: http://localhost:5000
echo Website: http://localhost:8000
echo.
echo Check the other windows for server status.
echo Close this window when done.
echo ========================================
pause