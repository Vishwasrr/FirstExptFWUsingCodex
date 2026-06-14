param(
    [string]$Tags = "",
    [string]$Browser = "chrome",
    [string]$Headless = "false"
)

$env:BROWSER = $Browser
$env:HEADLESS = $Headless

New-Item -ItemType Directory -Force -Path reports | Out-Null

if ($Tags -eq "") {
    behave --format json.pretty --outfile reports/behave.json
} else {
    behave --tags $Tags --format json.pretty --outfile reports/behave.json
}

$behaveExitCode = $LASTEXITCODE

if (Test-Path reports/behave.json) {
    python -m src.utils.report_generator
}

exit $behaveExitCode
