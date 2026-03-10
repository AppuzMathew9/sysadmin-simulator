# ==============================================================================
# Server Guardian - Windows Monitoring Script (PowerShell)
# This script monitors CPU, RAM, Disk, and Network Connectivity.
# ==============================================================================

$LogFile = "server_log.txt"
$Timestamp = Get-Date -Format "yyyy-MM-dd HH:mm:ss"

# Create log file if it doesn't exist
if (-not (Test-Path $LogFile)) { New-Item -ItemType File -Path $LogFile }

$Output = @()
$Output += "------------------------------------------------------------"
$Output += "SERVER HEALTH CHECK (WINDOWS) - $Timestamp"
$Output += "------------------------------------------------------------"

$Output += "[1] CPU LOAD"
$CPU = Get-CimInstance Win32_Processor | Select-Object -ExpandProperty LoadPercentage
$Output += "CPU Load: $CPU%"
$Output += ""

$Output += "[2] MEMORY USAGE"
$Mem = Get-CimInstance Win32_OperatingSystem | Select-Object TotalVisibleMemorySize, FreePhysicalMemory
$TotalMem = [Math]::Round($Mem.TotalVisibleMemorySize / 1MB, 2)
$FreeMem = [Math]::Round($Mem.FreePhysicalMemory / 1MB, 2)
$UsedMem = $TotalMem - $FreeMem
$Output += "Total: $TotalMem GB | Used: $UsedMem GB | Free: $FreeMem GB"
$Output += ""

$Output += "[3] DISK USAGE (C:)"
$Disk = Get-PSDrive C | Select-Object Used, Free
$UsedDisk = [Math]::Round($Disk.Used / 1GB, 2)
$FreeDisk = [Math]::Round($Disk.Free / 1GB, 2)
$Output += "C: Drive -> Used: $UsedDisk GB | Free: $FreeDisk GB"
$Output += ""

$Output += "[4] SERVICE STATUS: Windows Update (Example)"
# On Windows, we'll monitor 'wuauserv' (Windows Update) as a proxy for a service check
$Service = Get-Service -Name "wuauserv" -ErrorAction SilentlyContinue
if ($Service) {
    if ($Service.Status -eq "Running") {
        $Output += "SUCCESS: Windows Update service is running."
    } else {
        $Output += "WARNING: Windows Update service is $($Service.Status)."
        "ALERT: Service status change detected at $Timestamp" | Out-File -FilePath $LogFile -Append
    }
} else {
    $Output += "ERROR: Target service not found."
}
$Output += ""

$Output += "[5] NETWORK CONNECTIVITY"
if (Test-Connection -ComputerName 8.8.8.8 -Count 1 -Quiet) {
    $Output += "SUCCESS: Internet connectivity confirmed."
} else {
    $Output += "CRITICAL: No internet access detected!"
}
$Output += "------------------------------------------------------------"
$Output += ""

# Output to console and append to log
$Output | ForEach-Object { Write-Output $_ }
$Output | Out-File -FilePath $LogFile -Append
