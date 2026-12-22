param(
    [string]$Fichier,
    [string]$Retirer,
    [switch]$Remplacer
)

$racine = $PSScriptRoot
$corpus = Join-Path $racine 'data\corpus'
Set-Location $racine
if ([bool]$Fichier -eq [bool]$Retirer) {
    throw 'Indiquez un fichier avec -Fichier ou -Retirer.'
}
if ($Fichier) {
    $source = Get-Item -LiteralPath $Fichier -ErrorAction Stop
    if ($source.Extension -ne '.md') { throw 'Un fichier Markdown est requis.' }
    $cible = Join-Path $corpus $source.Name
    if ((Test-Path -LiteralPath $cible) -and -not $Remplacer) {
        throw 'Ce document existe déjà. Utilisez -Remplacer pour le modifier.'
    }
    Copy-Item -LiteralPath $source.FullName -Destination $cible -Force
    if ($Remplacer) { python -m rag.ingest --vider } else { python -m rag.ingest }
} else {
    $nom = Split-Path $Retirer -Leaf
    $cible = Join-Path $corpus $nom
    if (-not (Test-Path -LiteralPath $cible)) { throw 'Document introuvable.' }
    Remove-Item -LiteralPath $cible -Confirm
    if (Test-Path -LiteralPath $cible) { return }
    python -m rag.ingest --vider
}
if ($LASTEXITCODE -ne 0) { throw 'Indexation échouée. Vérifiez les dépendances et relancez avec --vider.' }
Write-Host 'Redémarrez ensuite l’API.'
