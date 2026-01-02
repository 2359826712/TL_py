@echo off
setlocal enabledelayedexpansion

:: 设置源文件夹和目标ZIP文件的路径
set "source_folder1=%~dp0scripts"
set "source_folder2=%~dp0pic"
set "destination_zip=C:\gitlab\steamtl\resource.zip"

:: 清除可能存在的旧ZIP文件
if exist "%destination_zip%" del "%destination_zip%"

:: 创建一个临时文件夹来存放两个源文件夹的内容
set "temp_folder=%TEMP%\temp_resource"
if not exist "%temp_folder%" md "%temp_folder%"

:: 将两个源文件夹的内容复制到临时文件夹
xcopy /E /I "%source_folder1%" "%temp_folder%\scripts"
xcopy /E /I "%source_folder2%" "%temp_folder%\pic"

:: 使用powershell将临时文件夹的内容压缩成ZIP文件
powershell -Command "Compress-Archive -Path '%temp_folder%\*' -DestinationPath '%destination_zip%'"

:: 清理临时文件夹
rd /S /Q "%temp_folder%"

echo 文件已成功打包到 %destination_zip%
endlocal