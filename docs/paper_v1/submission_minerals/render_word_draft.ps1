param([Parameter(Mandatory=$true)][string]$OutputDirectory, [string]$SourceDirectory = (Join-Path $PSScriptRoot 'word_draft'))
$ErrorActionPreference = 'Stop'
$source = [IO.Path]::GetFullPath($SourceDirectory)
$output = [IO.Path]::GetFullPath($OutputDirectory)
New-Item -ItemType Directory -Path $output -Force | Out-Null
$word = $null
$document = $null
try {
    $word = New-Object -ComObject Word.Application
    if ($word.Documents.Count -ne 0) {
        throw 'Refusing to use a Word instance containing existing documents'
    }
    $word.Visible = $false
    $word.DisplayAlerts = 0
    foreach ($name in @('manuscript_en','supplementary_notes_en')) {
        $inputPath = Join-Path $source ($name + '.docx')
        $pdfPath = Join-Path $output ($name + '.pdf')
        $document = $word.Documents.Open($inputPath, $false, $true)
        $document.Repaginate()
        $pages = $document.ComputeStatistics(2)
        $document.ExportAsFixedFormat($pdfPath, 17)
        $document.Close(0)
        [Runtime.InteropServices.Marshal]::FinalReleaseComObject($document) | Out-Null
        $document = $null
        [pscustomobject]@{document=$name;pages=$pages;pdf=$pdfPath} | ConvertTo-Json -Compress
    }
} finally {
    if ($null -ne $document) {
        $document.Close(0)
        [Runtime.InteropServices.Marshal]::FinalReleaseComObject($document) | Out-Null
    }
    if ($null -ne $word) {
        if ($word.Documents.Count -eq 0) { $word.Quit() }
        [Runtime.InteropServices.Marshal]::FinalReleaseComObject($word) | Out-Null
    }
}
