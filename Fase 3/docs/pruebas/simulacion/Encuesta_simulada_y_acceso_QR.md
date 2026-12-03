# EcoLearn: encuesta simulada y guía de acceso por QR

Anexo de planificación. La encuesta contiene datos sintéticos; la guía describe un despliegue propuesto. No acredita usuarios externos, sesiones UAT, un puntaje SUS ni un servicio público en funcionamiento.

## 1. Encuesta de aceptación: ejercicio con 70 registros sintéticos

Objetivo: ensayar cómo se tabularía una encuesta posterior al uso del escáner y del mapa. No se reclutaron personas ni se recogieron respuestas para este anexo. No se mezclaron la encuesta inicial de 14 respuestas ni el comentario cualitativo de P01.

Instrumento: responder de 1 a 5 (1 = nada; 2 = poco; 3 = moderadamente; 4 = bastante; 5 = mucho). En una aplicación real, ofrecer «no probé esta función» por separado y publicar el número de respuestas válidas por pregunta. En este ejercicio no hay datos faltantes.

| Ítem | Pregunta |
|---|---|
| Q1 | ¿Te resultó fácil iniciar un escaneo? |
| Q2 | ¿Te quedó claro cómo mejorar la foto si el escáner no pudo identificar el residuo? |
| Q3 | ¿Te resultó útil la recomendación para separar el residuo? |
| Q4 | ¿El mapa mostró información útil para decidir dónde llevar tu residuo? |
| Q5 | En general, ¿usarías EcoLearn para orientarte al reciclar? |

Método de generación: se fijaron de antemano las cantidades de cada puntuación que aparecen abajo. Para cada pregunta, en orden Q1–Q5, se creó la lista ordenada de puntuaciones y se barajó con un mismo generador Python random.Random(701). Se asignaron los valores por fila a SIM-001…SIM-070. Las combinaciones individuales son artificiales; no deben usarse para inferir correlaciones.

Indicador principal: aceptación general = respuestas 4 o 5 en Q5 / respuestas válidas en Q5 × 100. Se eligió la distribución de Q5 para ilustrar el umbral solicitado de al menos 80 % (56 de 70). Los demás ítems son diagnósticos, no entran en el denominador de aceptación.

| Ítem | 1 | 2 | 3 | 4 | 5 | 4 o 5 | % favorable |
|---|---|---|---|---|---|---|---|
| Q1 | 2 | 4 | 9 | 32 | 23 | 55/70 | 78,6 % |
| Q2 | 4 | 8 | 13 | 28 | 17 | 45/70 | 64,3 % |
| Q3 | 1 | 3 | 7 | 31 | 28 | 59/70 | 84,3 % |
| Q4 | 3 | 5 | 11 | 30 | 21 | 51/70 | 72,9 % |
| Q5 | 2 | 3 | 6 | 35 | 24 | 59/70 | 84,3 % |

Resultado simulado: 59 de 70 respuestas favorables en Q5 (84,3 %); 6 intermedias y 5 de baja disposición. Supera el umbral por 3 registros. No es una estimación de aceptación real ni del porcentaje de residuos correctamente clasificados.

Lectura para diseñar la prueba: en el escenario construido, la recomendación de reciclaje es el aspecto mejor puntuado (59/70); recuperarse de una foto difícil es el más débil (45/70). El mapa obtiene 51/70. En una próxima sesión real conviene observar si la persona logra reintentar con mejor luz y cómo interpreta la ausencia de puntos en su comuna. Esas prioridades también responden al comentario de P01; las cifras simuladas no lo confirman estadísticamente.

Datos fila por fila: respuestas_simuladas_70.csv, en la misma carpeta. Verificación en una hoja de cálculo: contar los valores 4 y 5 de la columna Q5 y dividir por sus 70 valores numéricos.

## 2. Acceso externo: un QR que abre la aplicación

Propuesta para pruebas puntuales: ejecutar Docker Compose en un PC del equipo y publicar únicamente el frontend mediante Cloudflare Tunnel. El QR codifica una URL HTTPS, no instala la aplicación ni mantiene encendido el servidor. Quien lo escanee en otra red no puede usar la dirección 127.0.0.1 del anfitrión.

Recorrido: teléfono → URL HTTPS del QR → Cloudflare → conexión saliente de cloudflared en el PC → 127.0.0.1:5173 → frontend Nginx. Las llamadas a /api/ pasan por el mismo Nginx a backend:8000 → modelo best.pt y MySQL, según la operación. No se necesita abrir MySQL o FastAPI a Internet ni habilitar CORS con comodines.

### Preparar y probar el equipo anfitrión (Windows)

Requisitos: Docker Desktop en ejecución, copia del repositorio con el entorno ya configurado, acceso a Internet y permiso para usar un túnel en esa red. En el PC de un compañero, usar la ruta de su propia copia. No incluir el archivo .env ni tokens en el QR o en GitHub.

```powershell
cd "C:\Users\bruno diaz\Desktop\version del ema capstone\Capstone\Fase 3"
docker compose up --build -d
docker compose ps
(Invoke-WebRequest -UseBasicParsing http://127.0.0.1:5173/).StatusCode
Invoke-RestMethod http://127.0.0.1:5173/api/health
```

Comprobar que la web devuelve 200, que el backend informa conexión con MySQL y que carga best.pt. Compose publica frontend 5173 y backend 8000 en loopback; MySQL usa 3307 en el anfitrión por defecto. Mantener esas vinculaciones y el proxy /api del proyecto.

### Crear el enlace temporal y el QR

Instalar cloudflared si no está disponible. Abrir una nueva terminal si la instalación cambió el PATH. Ejecutar el túnel en el anfitrión Windows, no dentro de otro contenedor:

```powershell
winget install --id Cloudflare.cloudflared -e
cloudflared tunnel --url http://127.0.0.1:5173
```

Copiar la URL https://…trycloudflare.com que imprima cloudflared y dejar esa terminal abierta. En Microsoft Edge abrir esa URL, usar el menú contextual «Crear código QR para esta página» y descargar el PNG. Generarlo desde la URL pública exacta, no desde localhost. El QR temporal debe reemplazarse si cambia la URL.

Verificación desde otra red: desconectar el Wi-Fi del teléfono, escanear el PNG con datos móviles y comprobar que abre EcoLearn. Probar un escaneo con una foto sin datos personales y consultar el mapa. La cámara requiere permiso del navegador y HTTPS; si se deniega el permiso, comprobar si la selección de archivo permite continuar. Registrar fecha, versión, dispositivo y resultado real antes de anunciar el acceso. Para finalizar la exposición temporal, pulsar Ctrl+C en la terminal de cloudflared.

### Red, acceso estable y continuidad

El túnel inicia la conexión hacia fuera: no requiere IP pública fija, redirección de puertos del router ni reglas de entrada para 5173, 8000 o 3307. Una red institucional puede bloquear el tráfico saliente del túnel (Cloudflare utiliza el puerto 7844 por UDP o TCP); si no conecta, consultar al administrador. No desactivar el firewall. Un enlace público permite enviar fotos y consumir capacidad del equipo: para un piloto privado usar control de acceso, no confiar en que el QR sea secreto.

Para conservar el mismo QR: usar un dominio administrado en Cloudflare y un túnel con nombre. En el panel de Cloudflare crear un túnel, instalar su conector en el PC siguiendo el comando que genere el panel y publicar un hostname HTTPS con servicio HTTP en http://127.0.0.1:5173. Para acceso restringido, configurar Cloudflare Access para los participantes antes de compartir el enlace. Generar el QR una sola vez para ese hostname. Si cambia el PC, configurar el nuevo conector y comprobar la app y sus datos antes de retirar el anterior; el dominio no traslada la base de datos.

Disponibilidad 24/7: deben seguir activos el PC, Docker Desktop, los tres contenedores, cloudflared y la conexión. Suspensión, cortes de luz, actualizaciones, reinicios y saturación del modelo interrumpen la prueba. Evitar la suspensión mientras se sirve la demo, prever respaldo del volumen MySQL, revisar espacio y consumo y probar la recuperación tras un reinicio. Un túnel rápido es para demostraciones, no garantiza disponibilidad. Si el uso es permanente, preferir un anfitrión dedicado. Para una demo solo por Wi-Fi, la configuración actual de loopback tampoco expone la app a la LAN; no confundir esa modalidad con acceso desde Internet.

Referencias: configuración del proyecto en Fase 3/docker-compose.yml y Fase 3/ecoscan-frontend/nginx.conf. Guías del proveedor: https://developers.cloudflare.com/cloudflare-one/networks/connectors/cloudflare-tunnel/ y https://developers.cloudflare.com/cloudflare-one/networks/connectors/cloudflare-tunnel/do-more-with-tunnels/trycloudflare/ .
