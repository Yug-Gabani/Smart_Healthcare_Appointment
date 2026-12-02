# Headless JMeter runner for PulseCare NFR load test.
#
# Usage:
#   .\run-jmeter.ps1                                                    # local backend
#   .\run-jmeter.ps1 -BaseUrl "https://smart-healthcare-appointment-1-gsjm.onrender.com"
#   .\run-jmeter.ps1 -BaseUrl "http://localhost:8080" -Email "test@example.com" -Password "Pass@123"
#
# Generates:
#   results\run-<timestamp>\results.jtl   - raw JTL log
#   results\run-<timestamp>\report\       - HTML dashboard (open index.html)

param(
  [string]$BaseUrl  = "http://localhost:8080",
  [string]$Email    = "loadtest.patient@example.com",
  [string]$Password = "LoadTest@123",
  [string]$JmeterHome = $env:JMETER_HOME
)

$ErrorActionPreference = "Stop"
$here = Split-Path -Parent $MyInvocation.MyCommand.Path

# ---- Parse BaseUrl into protocol / host / port ----
try {
  $uri = [System.Uri]$BaseUrl
} catch {
  Write-Host "ERROR: BaseUrl '$BaseUrl' is not a valid URL." -ForegroundColor Red
  exit 1
}
$Protocol = $uri.Scheme
$TargetHost = $uri.Host
if ($uri.IsDefaultPort) {
  if ($Protocol -eq "https") { $TargetPort = 443 } else { $TargetPort = 80 }
} else {
  $TargetPort = $uri.Port
}

# ---- Locate jmeter.bat ----
if (-not $JmeterHome) {
  $candidates = @(
    "C:\apache-jmeter",
    "C:\apache-jmeter-5.6.3",
    "$env:USERPROFILE\apache-jmeter",
    "$env:USERPROFILE\apache-jmeter-5.6.3"
  )
  foreach ($c in $candidates) {
    if (Test-Path "$c\bin\jmeter.bat") { $JmeterHome = $c; break }
  }
}
if (-not $JmeterHome -or -not (Test-Path "$JmeterHome\bin\jmeter.bat")) {
  Write-Host "ERROR: Could not find jmeter.bat." -ForegroundColor Red
  Write-Host "Set `$env:JMETER_HOME to the folder containing bin\jmeter.bat, or install JMeter to C:\apache-jmeter." -ForegroundColor Yellow
  exit 1
}
Write-Host "Using JMeter at: $JmeterHome" -ForegroundColor Cyan

# ---- Timestamped output folder ----
$stamp = Get-Date -Format "yyyyMMdd-HHmmss"
$runDir = Join-Path $here "results\run-$stamp"
$jtl    = Join-Path $runDir "results.jtl"
$report = Join-Path $runDir "report"
New-Item -ItemType Directory -Force -Path $runDir | Out-Null

Write-Host ""
Write-Host "Target BASE_URL : $BaseUrl" -ForegroundColor Cyan
Write-Host "  Protocol      : $Protocol"
Write-Host "  Host          : $TargetHost"
Write-Host "  Port          : $TargetPort"
Write-Host "Test user       : $Email"
Write-Host "Output          : $runDir"
Write-Host ""

# ---- Warm-up ping (helps if target is a Render free-tier cold instance) ----
try {
  Write-Host "Warming up target..." -ForegroundColor Yellow
  Invoke-WebRequest -Uri "$BaseUrl/api/ping" -TimeoutSec 60 -UseBasicParsing | Out-Null
  Write-Host "  -> ping OK" -ForegroundColor Green
} catch {
  Write-Host "  -> ping failed (continuing anyway): $_" -ForegroundColor Yellow
}

# ---- Run JMeter in non-GUI mode ----
$jmx = Join-Path $here "pulsecare-load-test.jmx"
$jmeterBat = Join-Path $JmeterHome "bin\jmeter.bat"

& $jmeterBat `
  -n `
  -t $jmx `
  -l $jtl `
  -e `
  -o $report `
  "-JPROTOCOL=$Protocol" `
  "-JHOST=$TargetHost" `
  "-JPORT=$TargetPort" `
  "-JTEST_EMAIL=$Email" `
  "-JTEST_PASSWORD=$Password"

if ($LASTEXITCODE -ne 0) {
  Write-Host ""
  Write-Host "JMeter exited with code $LASTEXITCODE" -ForegroundColor Red
  exit $LASTEXITCODE
}

Write-Host ""
Write-Host "=== DONE ===" -ForegroundColor Green
Write-Host "Raw log    : $jtl"
Write-Host "HTML report: $report\index.html"
Write-Host ""
Write-Host "Opening HTML report..."
Start-Process (Join-Path $report "index.html")
