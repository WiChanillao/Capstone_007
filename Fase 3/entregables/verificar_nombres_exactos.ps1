$dir = Split-Path -Parent $MyInvocation.MyCommand.Path
try { [Console]::OutputEncoding = [Text.UTF8Encoding]::new($false) } catch {}
$faltan = 0
Write-Host "Verificando nombres exactos de la retroalimentacion..."
Write-Host
$nombres = @(
  "Documento de Inicio de Proyecto.md",
  "Documento de Inicio de Proyecto.docx",
  "Metodologia.md",
  "Metodologia.docx",
  "Product Vision.md",
  "Product Vision.docx",
  "Product Backlog.md",
  "Product Backlog.docx",
  "Sprint Backlog.md",
  "Sprint Backlog.docx",
  "Definition of Done.md",
  "Definition of Done.docx",
  "Retrospectivas.md",
  "Retrospectivas.docx",
  "SRS.md",
  "SRS.docx",
  "Arquitectura.md",
  "Arquitectura.docx",
  "Modelo de Datos.md",
  "Modelo de Datos.docx",
  "Diagramas UML.md",
  "Diagramas UML.docx",
  "Requisitos No Funcionales.md",
  "Requisitos No Funcionales.docx",
  "Docker.md",
  "Docker.docx",
  "Pruebas.md",
  "Pruebas.docx",
  "Manual Tecnico.md",
  "Manual Tecnico.docx",
  "Innovacion.md",
  "Innovacion.docx",
  "README del repositorio.md",
  "README del repositorio.docx",
  "Metodología.md",
  "Metodología.docx",
  "Metodología declarada y justificada.md",
  "Metodología declarada y justificada.docx",
  "SRS (especificación de requisitos).md",
  "SRS (especificación de requisitos).docx",
  "Manual técnico.md",
  "Manual técnico.docx",
  "Innovación.md",
  "Innovación.docx",
  "README.md"
)
foreach ($nombre in $nombres) {
  if (Test-Path -LiteralPath (Join-Path $dir $nombre)) {
    Write-Host "OK: $nombre"
  } else {
    Write-Host "FALTA: $nombre"
    $faltan++
  }
}
if (-not (Test-Path -LiteralPath (Join-Path $dir '..\..\README.md'))) {
  Write-Host "FALTA: README.md del repositorio"
  $faltan++
}
Write-Host
if ($faltan -eq 0) {
  Write-Host "RESULTADO: todos los nombres exactos estan presentes."
} else {
  Write-Host "RESULTADO: faltan $faltan archivos."
}
