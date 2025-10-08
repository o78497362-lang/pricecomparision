@echo off
title SR Store - Website Server
color 0B
echo ========================================
echo          SR Store Website Server
echo ========================================
echo.
echo Starting file server for HTML pages...
echo Website will be available at: http://localhost:8000
echo.
echo Keep this window open while using the website
echo Press Ctrl+C to stop the server
echo ========================================
echo.
python serve_files.py