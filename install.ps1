param(
    [ValidateNotNullOrEmpty()]
    [string[]]$SkillRoot
)

$ErrorActionPreference = 'Stop'
$sourceRoot = Join-Path $PSScriptRoot 'skills'
$sources = @(Get-ChildItem -LiteralPath $sourceRoot -Directory | Where-Object {
    $_.Name -eq 'skid' -or $_.Name -like 'skid-*'
})
if ($sources.Count -eq 0) {
    throw "No skills found at $sourceRoot"
}
foreach ($source in $sources) {
    if (-not (Test-Path -LiteralPath (Join-Path $source.FullName 'SKILL.md') -PathType Leaf)) {
        throw "Missing SKILL.md at $($source.FullName)"
    }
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
    try {
        New-Item -Path $root -ItemType Directory -Force | Out-Null
    } catch {
        Write-Error -Message $_.Exception.Message -ErrorAction Continue
        $status = 1
        continue
    }

    foreach ($source in $sources) {
        $destination = Join-Path $root $source.Name
        if (Get-Item -LiteralPath $destination -Force -ErrorAction SilentlyContinue) {
            Write-Output "Kept existing $destination"
            continue
        }

        try {
            New-Item -Path $destination -ItemType Directory | Out-Null
            try {
                Get-ChildItem -LiteralPath $source.FullName -Force |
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
}
exit $status
