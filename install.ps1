# Windows 安装：把本目录下的技能链接到各工具的用户级技能目录。重复执行没有副作用。
# Windows 上用目录联接（junction），不需要管理员权限；在其他系统的 PowerShell 里用软链接。
# 在 PowerShell 里执行：powershell -ExecutionPolicy Bypass -File install.ps1
# 本文件带 UTF-8 BOM：Windows PowerShell 5.1 靠它才按 UTF-8 读中文，不要去掉。
$ErrorActionPreference = 'Stop'
$here = Split-Path -Parent $MyInvocation.MyCommand.Path
$onWindows = ($env:OS -eq 'Windows_NT')
$linkType = if ($onWindows) { 'Junction' } else { 'SymbolicLink' }
$dirs = @('.claude', '.agents', '.cursor') | ForEach-Object { Join-Path (Join-Path $HOME $_) 'skills' }
$failed = 0
Get-ChildItem -Path $here -Directory | Where-Object { Test-Path (Join-Path $_.FullName 'SKILL.md') } | ForEach-Object {
  $skill = $_
  foreach ($d in $dirs) {
    New-Item -ItemType Directory -Force -Path $d | Out-Null
    $target = Join-Path $d $skill.Name
    $item = Get-Item -LiteralPath $target -Force -ErrorAction SilentlyContinue
    if ($item) {
      if (-not ($item.Attributes -band [IO.FileAttributes]::ReparsePoint)) { Write-Host "跳过 $target：已有同名的真实目录，请先手动处理"; continue }
      $item.Delete()
    }
    New-Item -ItemType $linkType -Path $target -Target $skill.FullName | Out-Null
    if (Test-Path -LiteralPath (Join-Path $target 'SKILL.md')) {
      Write-Host "已链接 $target"
    } else {
      Write-Host "失败 $target：链接建好后读不到 SKILL.md"
      $failed++
    }
  }
}
$models = Join-Path (Join-Path $HOME '.zk') '模型.md'
if (-not (Test-Path -LiteralPath $models)) {
  Write-Host ("提示：还没有本机模型配置。需要时复制 {0} 到 {1} 再改；不配也能用。" -f (Join-Path (Join-Path $here 'zk') '模型.示例.md'), $models)
}
if ($failed -gt 0) { Write-Host "有 $failed 个链接没建成。"; exit 1 }
