$ErrorActionPreference = 'Stop'
Set-Location (Split-Path $PSScriptRoot)
New-Item -ItemType Directory -Force data/raw,data/processed,arcgis,styles,logs,output | Out-Null
$env:PYTHONUTF8=1
$python = Join-Path $env:ProgramFiles 'ArcGIS\Pro\bin\Python\envs\arcgispro-py3\python.exe'
foreach ($stage in '01','dem','schema','prepare','terrain','build','stock','paper','refine','relief_style','final_style','publish_art') {
  "$stage $(Get-Date)" | Tee-Object -FilePath logs/pipeline.log -Append
  & $python "scripts/$stage.py" | Tee-Object -FilePath logs/pipeline.log -Append
  if ($LASTEXITCODE) { throw "Failed at $stage" }
}
