# Claude 응답이 끝나면 Windows 알림 표시 (Stop 훅). 추가 설치 불필요.
Add-Type -AssemblyName System.Windows.Forms, System.Drawing
$n = New-Object System.Windows.Forms.NotifyIcon
$n.Icon = [System.Drawing.SystemIcons]::Information
$n.Visible = $true
$n.ShowBalloonTip(5000, "Claude Code", "작업이 끝났습니다.", "Info")
[System.Media.SystemSounds]::Asterisk.Play()
Start-Sleep -Seconds 5  # 프로세스가 바로 끝나면 알림이 사라짐
$n.Dispose()
