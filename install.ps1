param(
    [ValidateNotNullOrEmpty()]
    [string[]]$SkillRoot
)

$ErrorActionPreference = 'Stop'
$source = Join-Path $PSScriptRoot 'skills/skid'
if (-not (Test-Path -LiteralPath (Join-Path $source 'SKILL.md') -PathType Leaf)) {
    throw "Missing skill at $source"
}

if (-not $SkillRoot) {
    $claudeRoot = $env:CLAUDE_CONFIG_DIR
    if (-not $claudeRoot) { $claudeRoot = Join-Path $HOME '.claude' }
    $configRoot = $env:XDG_CONFIG_HOME
    if (-not $configRoot) { $configRoot = Join-Path $HOME '.config' }

    $SkillRoot = @(
        (Join-Path $HOME '.agents/skills')
        (Join-Path $claudeRoot 'skills')
        (Join-Path $configRoot 'agents/skills')
    )
}

$status = 0
foreach ($root in $SkillRoot) {
    $destination = Join-Path $root 'skid'
    if (Get-Item -LiteralPath $destination -Force -ErrorAction SilentlyContinue) {
        Write-Output "Kept existing $destination"
        continue
    }

    try {
        New-Item -Path $root -ItemType Directory -Force | Out-Null
        New-Item -Path $destination -ItemType Directory | Out-Null
        try {
            Get-ChildItem -LiteralPath $source -Force |
                Copy-Item -Destination $destination -Recurse -Force
        } catch {
            Remove-Item -LiteralPath $destination -Recurse -Force
            throw
        }
        Write-Output "Installed $destination"
    } catch {
        Write-Error -Message $_.Exception.Message -ErrorAction Continue
        $status = 1
    }
}
exit $status
