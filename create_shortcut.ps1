$WshShell = New-Object -ComObject WScript.Shell
$DesktopPath = [System.Environment]::GetFolderPath("Desktop")
$Shortcut = $WshShell.CreateShortcut("$DesktopPath\YouTube Master Downloader.lnk")
$Shortcut.TargetPath = "c:\proyectos_python\MisApps\YouTube_Donwload\run_app.bat"
$Shortcut.WorkingDirectory = "c:\proyectos_python\MisApps\YouTube_Donwload"
$Shortcut.IconLocation = "c:\proyectos_python\MisApps\YouTube_Donwload\icon.ico"
$Shortcut.Save()
Write-Host "Shortcut created successfully on the desktop."
