param(
    [string]$Marker = "",
    [string]$Environment = "qa"
)

$env:TEST_ENV = $Environment

$pytestArgs = @("--html=reports/report.html", "--self-contained-html")
if ($Marker) {
    $pytestArgs += @("-m", $Marker)
}

python -m pytest @pytestArgs
