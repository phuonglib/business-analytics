# Cài skill "business-analytics" cho Claude Code, Codex và Antigravity (Windows PowerShell)
# Cách dùng:
#   powershell -ExecutionPolicy Bypass -File .\install.ps1                 # cài cho cả ba (cấp người dùng)
#   powershell -ExecutionPolicy Bypass -File .\install.ps1 -Target claude  # chỉ Claude
#   powershell -ExecutionPolicy Bypass -File .\install.ps1 -Project D:\DuAn  # cài vào một dự án (.claude/skills và .agents/skills)
param(
    [ValidateSet('all', 'claude', 'codex', 'antigravity')]
    [string]$Target = 'all',
    [string]$Project = ''
)

$ErrorActionPreference = 'Stop'
$skillName = 'business-analytics'
$src = $PSScriptRoot
$items = @('SKILL.md', 'references')

function Copy-Skill([string]$destRoot) {
    $dest = Join-Path $destRoot $skillName
    New-Item -ItemType Directory -Force -Path $dest | Out-Null
    foreach ($i in $items) {
        Copy-Item -Path (Join-Path $src $i) -Destination $dest -Recurse -Force
    }
    Write-Host "  -> $dest"
}

if ($Project) {
    Write-Host "Cài vào dự án: $Project"
    if ($Target -in 'all', 'claude') { Copy-Skill (Join-Path $Project '.claude\skills') }
    if ($Target -in 'all', 'codex', 'antigravity') { Copy-Skill (Join-Path $Project '.agents\skills') }
    exit 0
}

$h = $env:USERPROFILE
if ($Target -in 'all', 'claude') {
    Write-Host 'Claude Code:'
    Copy-Skill (Join-Path $h '.claude\skills')
}
if ($Target -in 'all', 'codex') {
    Write-Host 'Codex (tài liệu OpenAI dùng cả hai vị trí; cài cả hai cho chắc):'
    $codexHome = if ($env:CODEX_HOME) { $env:CODEX_HOME } else { Join-Path $h '.codex' }
    Copy-Skill (Join-Path $codexHome 'skills')
    Copy-Skill (Join-Path $h '.agents\skills')
}
if ($Target -in 'all', 'antigravity') {
    Write-Host 'Antigravity (đường dẫn đã đổi qua các phiên bản; cài cả hai):'
    Copy-Skill (Join-Path $h '.gemini\config\skills')
    Copy-Skill (Join-Path $h '.gemini\antigravity\skills')
}
Write-Host 'Xong. Khởi động lại ứng dụng nếu skill chưa hiện.'
