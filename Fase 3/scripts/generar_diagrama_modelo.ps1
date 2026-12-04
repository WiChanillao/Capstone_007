Add-Type -AssemblyName System.Drawing
$ErrorActionPreference = 'Stop'
$path = Join-Path $PSScriptRoot '..\docs\modelo-datos\diagrama_relacional.png'
$path = [IO.Path]::GetFullPath($path)
$W=1650; $H=1430; $cw=500; $ch=190; $xs=@(35,575,1115); $ys=@(115,365,615,865,1115)
$bmp=[Drawing.Bitmap]::new($W,$H)
$g=[Drawing.Graphics]::FromImage($bmp); $g.SmoothingMode=[Drawing.Drawing2D.SmoothingMode]::AntiAlias; $g.TextRenderingHint=[Drawing.Text.TextRenderingHint]::AntiAliasGridFit; $g.Clear([Drawing.Color]::White)
$fontTitle=[Drawing.Font]::new('Segoe UI',13,[Drawing.FontStyle]::Bold)
$fontBody=[Drawing.Font]::new('Segoe UI',10,[Drawing.FontStyle]::Regular)
$fontSmall=[Drawing.Font]::new('Segoe UI',9,[Drawing.FontStyle]::Regular)
$fontHead=[Drawing.Font]::new('Segoe UI',22,[Drawing.FontStyle]::Bold)
$fontSub=[Drawing.Font]::new('Segoe UI',10,[Drawing.FontStyle]::Regular)
$navy=[Drawing.SolidBrush]::new([Drawing.Color]::FromArgb(30,58,95)); $light=[Drawing.SolidBrush]::new([Drawing.Color]::FromArgb(239,246,255)); $white=[Drawing.SolidBrush]::new([Drawing.Color]::White); $ink=[Drawing.SolidBrush]::new([Drawing.Color]::FromArgb(31,41,55)); $muted=[Drawing.SolidBrush]::new([Drawing.Color]::FromArgb(75,85,99)); $border=[Drawing.Pen]::new([Drawing.Color]::FromArgb(100,116,139),1.5); $fkPen=[Drawing.Pen]::new([Drawing.Color]::FromArgb(37,99,235),2.2); $logicalPen=[Drawing.Pen]::new([Drawing.Color]::FromArgb(234,88,12),2.2); $logicalPen.DashStyle=[Drawing.Drawing2D.DashStyle]::Dash
$g.DrawString('Modelo entidad-relación · EcoLearn / EcoScan · esquema MySQL 8 (15 tablas)',$fontHead,$ink,[Drawing.PointF]::new(35,25))
$g.DrawString('Líneas azules: FK declaradas en SQL  |  Línea naranja discontinua: vínculo lógico de aplicación, sin FK  |  PK/FK = claves primaria/foránea',$fontSub,$muted,[Drawing.PointF]::new(38,65))
$nodes=@(
 @{id='sesion'; c=0;r=0; fields=@('PK id_sesion','creada_en')},
 @{id='escaneos';c=1;r=0;fields=@('PK id','id_sesion (lógico)','fecha, conteos por material')},
 @{id='inferencia';c=2;r=0;fields=@('PK id_inferencia','FK id_sesion','FK id_material','resultado, confianza, latencia')},
 @{id='habito';c=0;r=1;fields=@('PK id_habito','titulo, descripcion')},
 @{id='habito_cumplido';c=1;r=1;fields=@('PK/FK id_sesion','PK/FK id_habito','marcado')},
 @{id='material';c=2;r=1;fields=@('PK id_material','FK id_contenedor','nombre')},
 @{id='contenedor';c=0;r=2;fields=@('PK id_contenedor','nombre, color')},
 @{id='instruccion';c=1;r=2;fields=@('PK id_instruccion','FK id_material','tipo RECICLAR / REUTILIZAR')},
 @{id='punto_material';c=2;r=2;fields=@('PK/FK id_punto','PK/FK id_material')},
 @{id='recurso_externo';c=0;r=3;fields=@('PK id_recurso','FK id_instruccion','nombre, URL')},
 @{id='paso_instruccion';c=1;r=3;fields=@('PK id_paso','FK id_instruccion','orden, texto')},
 @{id='punto_limpio';c=2;r=3;fields=@('PK id_punto','FK id_comuna','direccion, horario, coordenadas')},
 @{id='banner_impacto';c=0;r=4;fields=@('PK id_banner','titulo, texto')},
 @{id='item_simulador';c=1;r=4;fields=@('PK id_item','agua, CO2 y residuos (factores)')},
 @{id='comuna';c=2;r=4;fields=@('PK id_comuna','nombre')}
)
$pos=@{}; foreach($n in $nodes){$pos[$n.id]=@{x=$xs[$n.c];y=$ys[$n.r]}}
$edges=@(
 @{a='sesion';b='escaneos';t='id_sesion · 1:N · lógico';logical=$true},
 @{a='sesion';b='inferencia';t='FK · 1:N'},
 @{a='sesion';b='habito_cumplido';t='FK · 1:N'},
 @{a='habito';b='habito_cumplido';t='FK · 1:N'},
 @{a='material';b='inferencia';t='FK · 1:N'},
 @{a='material';b='contenedor';t='FK · 1:N'},
 @{a='material';b='instruccion';t='FK · 1:N'},
 @{a='material';b='punto_material';t='FK · 1:N'},
 @{a='instruccion';b='recurso_externo';t='FK · 1:N'},
 @{a='instruccion';b='paso_instruccion';t='FK · 1:N'},
 @{a='comuna';b='punto_limpio';t='FK · 1:N'},
 @{a='punto_limpio';b='punto_material';t='FK · 1:N'}
)
foreach($e in $edges){$a=$pos[$e.a];$b=$pos[$e.b];$x1=$a.x+$cw/2;$y1=$a.y+$ch/2;$x2=$b.x+$cw/2;$y2=$b.y+$ch/2;$pen=if($e.logical){$logicalPen}else{$fkPen};$g.DrawLine($pen,[single]$x1,[single]$y1,[single]$x2,[single]$y2);$mx=($x1+$x2)/2;$my=($y1+$y2)/2;$g.DrawString($e.t,$fontSmall,$muted,[single]($mx-70),[single]($my-14))}
foreach($n in $nodes){$x=$xs[$n.c];$y=$ys[$n.r];$g.FillRectangle($light,$x,$y,$cw,$ch);$g.DrawRectangle($border,$x,$y,$cw,$ch);$g.FillRectangle($navy,$x,$y,$cw,36);$g.DrawString($n.id,$fontTitle,$white,[Drawing.PointF]::new($x+13,$y+7));$yy=$y+47;foreach($f in $n.fields){$g.DrawString('• '+$f,$fontBody,$ink,[Drawing.PointF]::new($x+15,$yy));$yy+=30}}
$g.DrawString('`banner_impacto` e `item_simulador` son catálogos independientes; los factores del simulador se aplican en la API, no mediante FK hacia `escaneos`.',$fontSub,$muted,[Drawing.RectangleF]::new(35,1325,1570,55))
$bmp.Save($path,[Drawing.Imaging.ImageFormat]::Png)
$g.Dispose();$bmp.Dispose();$fontTitle.Dispose();$fontBody.Dispose();$fontSmall.Dispose();$fontHead.Dispose();$fontSub.Dispose();$navy.Dispose();$light.Dispose();$white.Dispose();$ink.Dispose();$muted.Dispose();$border.Dispose();$fkPen.Dispose();$logicalPen.Dispose()
Write-Output $path
