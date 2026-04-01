@echo off
setlocal
chcp 65001 >nul
setlocal EnableDelayedExpansion
::ProvisionBot version 4.1.x
::Created by Matt Tekker 5/18/2024
::updated 4/01/26
::This Application is for creating user accounts from ERF data, or something like that.
echo ^*^*^*^*^*^*^*^* d('v'd) ProvBot ^*^*^*^*^*^*^*

for %%I in ("%~dp0..") do set "PROJECT_ROOT=%%~fI"
set "SCENES_FILE=%PROJECT_ROOT%\databae\shakespeare_scenes.json"
set "SUMMARIES_FILE=%PROJECT_ROOT%\databae\shakespeare_summaries.json"

set /a SCENE_COUNT=0
for /f %%C in ('findstr /b /c:"  {" "%SCENES_FILE%" ^| find /c /v ""') do set /a SCENE_COUNT=%%C
if %SCENE_COUNT% LEQ 0 exit /b 1

echo Press any key to start a new ProvBot session...
pause >nul

:LOOP
cls
set /a PICK_INDEX=(%RANDOM% %% %SCENE_COUNT%) + 1
set /a CUR_INDEX=0
set "IN_TARGET=0"
set "SCENE_PLAY="
set "SCENE_ACT="
set "SCENE_SCENE="
set "SCENE_TEXT="

for /f "usebackq delims=" %%L in ("%SCENES_FILE%") do (
    set "LINE=%%L"
    if "!LINE!"=="  {" (
        set /a CUR_INDEX+=1
        if !CUR_INDEX! EQU %PICK_INDEX% (set "IN_TARGET=1") else (set "IN_TARGET=0")
    )
    if "!IN_TARGET!"=="1" (
        echo(!LINE!| findstr /c:"    \"play\": " >nul && (
            set "T=!LINE:*: "=!"
            if "!T:~-1!"=="," set "T=!T:~0,-1!"
            set "SCENE_PLAY=!T:~0,-1!"
        )
        echo(!LINE!| findstr /c:"    \"act\": " >nul && (
            set "T=!LINE:*: "=!"
            if "!T:~-1!"=="," set "T=!T:~0,-1!"
            set "SCENE_ACT=!T:~0,-1!"
        )
        echo(!LINE!| findstr /c:"    \"scene\": " >nul && (
            set "T=!LINE:*: "=!"
            if "!T:~-1!"=="," set "T=!T:~0,-1!"
            set "SCENE_SCENE=!T:~0,-1!"
        )
        echo(!LINE!| findstr /c:"    \"text\": " >nul && (
            set "T=!LINE:*: "=!"
            set "SCENE_TEXT=!T:~0,-1!"
        )
    )
)

set "SUMM_TEXT="
set "CONTEXT_TEXT="
set /a IN_SUMM=0
set "CUR_PLAY="
set "CUR_ACT="
set "CUR_SCENE="

for /f "usebackq delims=" %%L in ("%SUMMARIES_FILE%") do (
    set "LINE=%%L"
    if "!LINE!"=="  {" (
        set "IN_SUMM=0"
        set "CUR_PLAY="
        set "CUR_ACT="
        set "CUR_SCENE="
    )
    echo(!LINE!| findstr /c:"    \"play\": " >nul && (
        set "T=!LINE:*: "=!"
        if "!T:~-1!"=="," set "T=!T:~0,-1!"
        set "CUR_PLAY=!T:~0,-1!"
    )
    echo(!LINE!| findstr /c:"    \"act\": " >nul && (
        set "T=!LINE:*: "=!"
        if "!T:~-1!"=="," set "T=!T:~0,-1!"
        set "CUR_ACT=!T:~0,-1!"
    )
    echo(!LINE!| findstr /c:"    \"scene\": " >nul && (
        set "T=!LINE:*: "=!"
        if "!T:~-1!"=="," set "T=!T:~0,-1!"
        set "CUR_SCENE=!T:~0,-1!"
    )
    if "!CUR_PLAY!"=="!SCENE_PLAY!" if "!CUR_ACT!"=="!SCENE_ACT!" if "!CUR_SCENE!"=="!SCENE_SCENE!" set "IN_SUMM=1"
    if "!IN_SUMM!"=="1" (
        echo(!LINE!| findstr /c:"    \"summary\": " >nul && (
            set "T=!LINE:*: "=!"
            if "!T:~-1!"=="," set "T=!T:~0,-1!"
            set "SUMM_TEXT=!T:~0,-1!"
        )
        echo(!LINE!| findstr /c:"    \"context\": " >nul && (
            set "T=!LINE:*: "=!"
            set "CONTEXT_TEXT=!T:~0,-1!"
        )
    )
)

set "BAR================================================================================"
echo !BAR!
echo !SCENE_PLAY! - Act !SCENE_ACT!, Scene !SCENE_SCENE!
echo !BAR!
echo !SCENE_TEXT!
echo.
echo !BAR!
echo SUMMARY
echo !BAR!
if defined SUMM_TEXT (
    echo !SUMM_TEXT!
    echo.
    echo CONTEXT
    echo !CONTEXT_TEXT!
) else (
    echo No cached summary found for this scene.
)

echo.
echo Press any key to continue...
pause >nul
goto LOOP
