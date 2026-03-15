$HostIP = "0.0.0.0"
$Port = 8000
$Url = "http://127.0.0.1:$Port"

Start-Job -ScriptBlock {
    param($OpenUrl)
    Start-Sleep -Seconds 1
    Start-Process $OpenUrl
} -ArgumentList $Url | Out-Null

python -m uvicorn main:app --reload --host $HostIP --port $Port
