@echo off
setlocal

REM Function to check if a string is a valid number
set "re=is^[0-9]*$"

REM Stop npm start server
if exist "C:\inetpub\wwwroot\asbanc_web\frontend\vue.pid" (
    for /f "tokens=1" %%i in (C:\inetpub\wwwroot\asbanc_web\frontend\vue.pid) do (
        echo Stopping npm start server with PID %%i
        rem Check if PID is a valid number
        echo %%i | findstr /r /c:"[0-9][0-9]*" >nul
        if errorlevel 1 (
            echo Invalid PID: %%i
        ) else (
            taskkill /PID %%i /F
            if "%ERRORLEVEL%" NEQ "0" (
                echo Failed to stop npm start server
                exit /b 1
            )
            del C:\inetpub\wwwroot\asbanc_web\frontend\vue.pid
            echo npm start server stopped successfully
        )
    )
) else (
    echo vue.pid file not found. npm start server may not be running.
)

REM Stop Django server
if exist "C:\inetpub\wwwroot\asbanc_web\django.pid" (
    for /f "tokens=1" %%i in (C:\inetpub\wwwroot\asbanc_web\django.pid) do (
        echo Stopping Django server with PID %%i
        rem Check if PID is a valid number
        echo %%i | findstr /r /c:"[0-9][0-9]*" >nul
        if errorlevel 1 (
            echo Invalid PID: %%i
        ) else (
            taskkill /PID %%i /F
            if "%ERRORLEVEL%" NEQ "0" (
                echo Failed to stop Django server
                exit /b 1
            )
            del C:\inetpub\wwwroot\asbanc_web\django.pid
            echo Django server stopped successfully
        )
    )
) else (
    echo django.pid file not found. Django server may not be running.
)

endlocal
