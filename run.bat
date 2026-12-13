
@echo off
setlocal

set "PYTHONPATH=%CD%"

python -m src.translator.main %*

exit /b %ERRORLEVEL%
