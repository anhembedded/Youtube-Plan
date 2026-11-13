@echo off
rem Run vidkit from the repository root on Windows: vidkit video-make <project folder>
set "PYTHONPATH=%~dp0tools\vidkit;%PYTHONPATH%"
python -m vidkit %*
