# Convert HTML files to .docx via Word COM (SaveAs2 format 16 = wdFormatXMLDocument).
# Batch mode: one Word session converts every pair listed in the manifest.
# Manifest format: one "htmlPath|docxPath" pair per line (UTF-8).
# Windows PowerShell 5.1 compatible. Called by build_book1_docx.py.
param(
    [Parameter(Mandatory=$true)][string]$ManifestPath
)

$ErrorActionPreference = 'Stop'
$word = $null
$doc = $null
$failed = 0
try {
    if (-not (Test-Path $ManifestPath)) { throw "Manifest not found: $ManifestPath" }
    $pairs = @(Get-Content $ManifestPath -Encoding UTF8 | Where-Object { $_.Trim() -ne '' })
    if ($pairs.Count -eq 0) { Write-Output "Word COM: nothing to convert"; exit 0 }

    $word = New-Object -ComObject Word.Application
    $word.Visible = $false
    $word.DisplayAlerts = 0

    foreach ($line in $pairs) {
        $parts = $line.Split('|')
        $htmlPath = $parts[0].Trim()
        $docxPath = $parts[1].Trim()
        try {
            if (-not (Test-Path $htmlPath)) { throw "HTML file not found: $htmlPath" }
            if (Test-Path $docxPath) { Remove-Item $docxPath -Force -Confirm:$false }
            # Open(FileName, ConfirmConversions, ReadOnly)
            $doc = $word.Documents.Open($htmlPath, $false, $true)
            # SaveAs2(FileName, FileFormat) ; 16 = wdFormatXMLDocument (.docx)
            $doc.SaveAs2($docxPath, 16)
            $doc.Close($false)
            $doc = $null
            Write-Output "Word COM: saved $docxPath"
        }
        catch {
            Write-Error "Word COM failed on '$htmlPath': $_" -ErrorAction Continue
            if ($null -ne $doc) { try { $doc.Close($false) } catch {} ; $doc = $null }
            $failed++
        }
    }
}
catch {
    Write-Error "Word COM conversion failed: $_" -ErrorAction Continue
    $failed++
}
finally {
    if ($null -ne $doc) { try { $doc.Close($false) } catch {} ; [void][Runtime.InteropServices.Marshal]::ReleaseComObject($doc) }
    if ($null -ne $word) { try { $word.Quit() } catch {} ; [void][Runtime.InteropServices.Marshal]::ReleaseComObject($word) }
    [GC]::Collect(); [GC]::WaitForPendingFinalizers()
}
if ($failed -gt 0) { exit 1 }
exit 0
