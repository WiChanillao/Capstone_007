@echo off
setlocal EnableDelayedExpansion
set "DIR=%~dp0"
set "FALTAN=0"

echo Verificando entregables de la retroalimentacion...
echo.

for %%F in (
  "Documento de Inicio de Proyecto.md"
  "Documento de Inicio de Proyecto.docx"
  "Metodologia.md"
  "Metodologia.docx"
  "Product Vision.md"
  "Product Vision.docx"
  "Product Backlog.md"
  "Product Backlog.docx"
  "Sprint Backlog.md"
  "Sprint Backlog.docx"
  "Definition of Done.md"
  "Definition of Done.docx"
  "Retrospectivas.md"
  "Retrospectivas.docx"
  "SRS.md"
  "SRS.docx"
  "Arquitectura.md"
  "Arquitectura.docx"
  "Modelo de Datos.md"
  "Modelo de Datos.docx"
  "Diagramas UML.md"
  "Diagramas UML.docx"
  "Requisitos No Funcionales.md"
  "Requisitos No Funcionales.docx"
  "Docker.md"
  "Docker.docx"
  "Pruebas.md"
  "Pruebas.docx"
  "Manual Tecnico.md"
  "Manual Tecnico.docx"
  "Innovacion.md"
  "Innovacion.docx"
  "README del repositorio.md"
  "README del repositorio.docx"
  "README.md"
) do (
  if exist "%DIR%%%~F" (
    echo OK: %%~F
  ) else (
    echo FALTA: %%~F
    set /a FALTAN+=1
  )
)

if exist "%DIR%..\..\README.md" (
  echo OK: README.md del repositorio
) else (
  echo FALTA: README.md del repositorio
  set /a FALTAN+=1
)

echo.
if "%FALTAN%"=="0" (
  echo RESULTADO: todos los archivos estan presentes.
) else (
  echo RESULTADO: faltan %FALTAN% archivos.
)
endlocal
