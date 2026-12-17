<#
.SYNOPSIS
Install the HREA skill into Antigravity, Claude Code, OpenAI Codex, or all supported harnesses.
.EXAMPLE
.\install.ps1 -Target antigravity
.\install.ps1 -Target all
#>
[CmdletBinding()]
param(
    [ValidateSet("antigravity", "claude", "codex", "all")]
    [string]$Target = "antigravity"
)

$ErrorActionPreference = "Stop"
$Root = Split-Path -Parent $MyInvocation.MyCommand.Path

$Targets = @{
    antigravity = Join-Path $HOME ".gemini\config\skills\hrea"
    claude      = Join-Path $HOME ".claude\skills\hrea"
    codex       = Join-Path $HOME ".codex\skills\hrea"
}

$Selected = if ($Target -eq "all") { $Targets.Keys } else { @($Target) }

foreach ($Name in $Selected) {
    $Dest = $Targets[$Name]
    New-Item -ItemType Directory -Force -Path $Dest | Out-Null
    Copy-Item (Join-Path $Root "SKILL.md"), (Join-Path $Root "bundle.md") $Dest -Force
    foreach ($Dir in @("references", "adapters")) {
        $DstDir = Join-Path $Dest $Dir
        if (Test-Path $DstDir) { Remove-Item $DstDir -Recurse -Force }
        Copy-Item (Join-Path $Root $Dir) $DstDir -Recurse -Force
    }
    Write-Host "Installed /hrea -> $Dest"
}
