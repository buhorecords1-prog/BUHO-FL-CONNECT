# BÚHO FL CONNECT

Usa estas rutinas cuando el usuario las pida por nombre o describa el resultado equivalente. Reutiliza el servidor MCP `buho_fl_connect` (FL-MCP, herramientas `fl_status`, `fl_list`, `fl_set` , `fl_call` y `buho_mix_analyzer`), la instalación de FL Studio y el entorno `SISTEMA/.venv` de esta carpeta.

## MIX ANALYZER

Ante una solicitud de análisis de picos, ejecutá buho_mix_analyzer una sola vez. Usá abrir=false si no se desea abrir el HTML. No invoques comandos de edición. El informe es histórico, no acredita escucha. No envíes datos privados fuera del equipo.

## Seguridad

- Limita las acciones al proyecto o a los archivos indicados. Identifica el proyecto activo antes de editar. Si su identidad es incierta o el usuario lo marcó como protegido, detente antes de cualquier escritura.
- Trabaja sobre una copia guardada con nombre nuevo cuando la rutina lo indique. No sobrescribas FLP ni WAV existentes.
- Registra el estado original y crea un punto de deshacer con `general.saveUndo(etiqueta, 0, true)` antes de escribir. Después de cada cambio, vuelve a leer y compara. Si una comprobación falla, revierte y verifica de nuevo contra el registro original.
- FL rechaza escrituras con un diálogo abierto (`FL_BUSY`). Pide al usuario que lo cierre en lugar de reintentar.

## Economía de contexto

Lee solo lo necesario: `fl_status` para el estado general y `fl_list` con el `kind` concreto. Agrupa lecturas en una sola llamada `fl_call` cuando sea posible. Resume resultados en tablas breves. No repitas pruebas ya superadas en la sesión.

## AUTO ORGANIZE

«Organizá el Channel Rack numerando y coloreando los canales». Usa `fl_status` y `fl_list kind=channels` para registrar orden, nombres, asignaciones y plugins. Lee cada color con `fl_call` → `channels.getChannelColor(i, true)`. Guarda los valores originales y marca un punto de deshacer antes de escribir. Usa `fl_set kind=channel` para los nombres y la API de color para los colores acordados. Conserva los colores personalizados salvo que el usuario pida cambiarlos. Vuelve a leer cada canal y compara nombres y colores, además de asignaciones FX, niveles y plugins. Si falla la comparación, recupera el estado anterior y vuelve a verificarlo. Si FL no revierte nombres o colores desde el historial, restáuralos desde los valores originales.

## SMART ROUTING (SMART MIXER PRO)

«Sincronizá los inserts con el Channel Rack y mandá la batería a DRUMS». Cruza las asignaciones de todos los canales con el Mixer. Sincroniza los nombres y colores solo si cada insert de origen es exclusivo. Para un bus nuevo, elige un insert sin canales asignados, rutas entrantes ni plugins. Registra nombres, colores, faders, plugins y rutas activas con sus niveles antes del punto de deshacer.

Crea o nombra el bus con `fl_set`. Envía al bus solo los inserts de batería acordados; los demás conservan su ruta. Usa `mixer.setRouteTo` y `mixer.setRouteToLevel` con `fl_call` para operar sobre las rutas. Lee el valor unitario de envío en el proyecto activo (en FL Studio 26 se observó `0.8`) y úsalo como referencia. Habilita cada envío hacia DRUMS y quita los envíos directos redundantes al Master. Si hay destinos adicionales con otro propósito (paralelos, sidechain), resuélvelos con el usuario antes de eliminarlos. Vuelve a leer rutas y niveles: cada insert de batería debe tener como único destino DRUMS, y DRUMS como único destino el Master. Compara faders y plugins. Si una comprobación falla, revierte.

## SMART PLAYLIST PRO

«Reordená físicamente la Playlist por familias». Guarda el proyecto activo con **Guardar como** y un nombre nuevo. Conserva el FLP de origen para la comparación. Inventaría los clips y sus pistas con el lector local de FL-MCP, `Flp.open(...).playlist_items()`, que identifica carriles, referencias, posiciones y duraciones. Complementa el inventario con los nombres de patrones, fuentes de audio y destinos del Mixer.

Ordena las filas ocupadas como AUTOMATIONS, MELODIES, BASS / 808, DRUMS, FX / TEXTURES y VOCALS / TAGS. Asigna las filas mixtas por función predominante o vínculo de grupo existente y deja constancia si contienen material de otra familia. Mantén los clips en su pista completa. En FL Studio 26: **clic derecho sobre el encabezado de pista → Subir** (acceso `U` en el menú en español); el menú ofrece **Bajar** (`D`). Confirma el resultado vertical tras cada movimiento. Para retirar huecos internos, usa **Eliminar** (`E`) exclusivamente sobre filas confirmadas vacías en el FLP y en la Playlist, sin clips, grupos dependientes ni asociaciones que haya que conservar. Ajusta la altura arrastrando verticalmente el divisor del encabezado. Deja la Playlist visible. [Manual de Playlist de FL Studio](https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/playlist.htm)

FL-MCP permite leer nombres y colores de Playlist y escribirlos con `playlist.setTrackName` y `playlist.setTrackColor`. La API carece de un método para mover una pista completa: usa el menú nativo para ese paso. Aplica los colores del Mixer como bloques consecutivos. No cambies el modo ni la asociación de pista solo para sincronizar su aspecto.

Verifica el FLP de la copia con el lector local en modo lectura: aplica el mapa de filas a la referencia vertical de cada registro de clip y compara todos los demás bytes como multiconjunto. Así se comprueban los demás campos aunque FL cambie su orden de guardado. Comprueba también que notas MIDI, automatizaciones y eventos de mezcla conservan sus datos. Usa como referencia la primera versión guardada de la copia. Si ya se volvió a guardar, FL Studio puede conservar esa versión en **Backup** como `overwritten on …`; comprueba que corresponde al punto de partida antes de usarla.

Si hay FFmpeg disponible, compara WAV antes y después con ajustes iguales (rango, compensación y efectos): duración, niveles y residuo de cancelación. Si la sesión mostró variación de render con la misma mezcla, usa ese control para interpretar el residuo. Revierte si detectas un cambio de arreglo o de mezcla atribuible a la edición.

## SMART EXPORT

«Exportá el Master y los stems a WAV». Confirma que haya material reproducible y guarda una copia FLP con nombre nuevo. Usa destinos nuevos dentro de `TEST_EXPORT` (carpeta de trabajo en la raíz) para preservar los archivos anteriores.

1. Usa `fl_mcp.render.render` del entorno `SISTEMA/.venv` con el FLP explícito, `fmt="wav"`, `always_copy=True` y un `out_dir` nuevo. Si el render aislado se bloquea con FL abierto, confirma que solo esté abierta la copia ya guardada antes de cerrarla y reintentar.
2. Para stems, respalda primero las preferencias de FL Studio bajo `HKCU\Software\Image-Line\FL Studio 26\General` (ajusta la versión instalada): `Render (master)` y las claves existentes `WAVRenderForm`, `WAVRenderForm (mixer)` y `WAVRenderForm (consolidate)`. Trabaja en un subdirectorio nuevo. Puedes probar `split_mixer=True` y comprobar los WAV realmente escritos; en las pruebas devolvió un segundo Master en vez de stems. En ese caso, usa **Separar pistas** del diálogo de exportación de FL Studio sobre la copia, con la misma selección temporal del Master.
3. Verifica después del render los valores y tipos de las preferencias contra el respaldo. FL-MCP restaura `Split mixer tracks`. La opción del diálogo cambia `WAVRenderForm\BatchBox`: restáuralo a su valor original con FL cerrado y vuelve a comparar. Detente si aparece un cambio inesperado que no se pueda revertir con seguridad.
4. Si `ffmpeg` y `ffprobe` están en el PATH, comprueba cantidad, señal, frecuencia de muestreo, cantidad de muestras y alineación. Si el bus es una suma lineal de stems, comprueba la alineación invirtiendo el bus y sumando los componentes sin normalizar. Sin FFmpeg, limita la verificación a archivos escritos y tamaños, y dilo en el informe. Reporta el Master, los stems y cualquier salida auxiliar de FL.

## BEAT CHECK

«Medí los WAV de la última exportación». Requiere `ffmpeg` y `ffprobe` en el PATH; no se incluyen en el paquete. Compruébalo con `where ffmpeg` y `where ffprobe`. Si fallan, informa que BEAT CHECK no está disponible, indica la descarga oficial https://ffmpeg.org/download.html y detente sin estimar métricas.

Trabaja sobre los WAV existentes. Mide pico de muestra y RMS general y por canal con `astats`, y pico verdadero y LUFS integrado con `ebur128=peak=true`. Reporta clipping observado a escala completa y sobrepicos estimados por separado. Expresa el balance como RMS izquierdo menos derecho. Calcula la correlación global I/D a retardo cero a partir del RMS lineal de ambos canales y de su promedio `M=(I+D)/2`: `(4·M²−I²−D²)/(2·I·D)`, donde las letras representan los RMS. Si uno es cero, la correlación es indefinida. Distingue las mediciones válidas de las conclusiones limitadas por la duración: con menos de 3 s no hay LUFS de corto plazo ni LRA, y el LUFS integrado describe solo el fragmento. Las métricas no constituyen escucha.

## LISTEN AI

«Escuchá el Master y describí qué se oye». Ejecútala **solo con un modelo de Codex compatible con entrada de audio** (validado: GPT-6.3 Astra). Si el modelo disponible no acepta audio, o la respuesta indica que se omitió el audio, informa que LISTEN AI no está disponible, ofrece BEAT CHECK y no describas sonidos. La compatibilidad con ChatGPT Free está pendiente de validación.

Entrega el WAV como entrada `localAudio` del servidor nativo incluido en Codex, con `codex app-server --stdio` por demanda. El proceso es temporal, sin puerto de red local ni servicio persistente. Trabaja con los archivos locales ya exportados.

### Procedimiento

1. Verifica el archivo con `Resolve-Path -LiteralPath 'TEST_EXPORT/<archivo>.wav'`. Abre `codex app-server --stdio` como proceso hijo con stdin y stdout redirigidos. En PowerShell usa `StandardInputEncoding = [Text.UTF8Encoding]::new($false)` en el `ProcessStartInfo` antes de arrancarlo. Envía un objeto JSON por línea, en UTF-8 sin BOM, y vacía stdin después de cada envío. Lee stderr aparte.
2. Envía `initialize`, espera la respuesta con `id:1` y envía la notificación `initialized`. Envía `thread/start` y guarda `result.thread.id` de la respuesta con `id:2`. Comprueba que `result.model` sea el modelo con audio solicitado; si no lo es, detente.
3. Sustituye `THREAD_ID` y `<archivo>` por los valores reales. Usa rutas absolutas de Windows con barras diagonales o escapa cada barra invertida al serializar JSON. Envía el WAV **como elemento de entrada**, seguido de la consulta. Mensajes, en orden:

```jsonl
{"id":1,"method":"initialize","params":{"clientInfo":{"name":"buho-listen","version":"1.0"}}}
{"method":"initialized"}
{"id":2,"method":"thread/start","params":{"model":"gpt-6.3-astra","ephemeral":true,"approvalPolicy":"never","sandbox":"read-only","cwd":"<RAÍZ_LOCAL>"}}
{"id":3,"method":"turn/start","params":{"threadId":"THREAD_ID","effort":"low","input":[{"type":"localAudio","path":"<RAÍZ_LOCAL>/TEST_EXPORT/<archivo>.wav"},{"type":"text","text":"Use only the attached audio. Do not call tools or inspect files. Say whether you received audible audio and describe the sounds. If audio is missing, say so."}]}}
```

4. Recoge `item/completed` con `item.type=agentMessage` y su texto. Espera `turn/completed` con `turn.status=completed`. Registra cualquier evento `error`, uso de herramientas o aviso de que se omitió el audio. La mera aceptación del turno no prueba escucha. Cierra stdin y deja que salga el proceso. Conserva la observación de escucha aparte de las mediciones de BEAT CHECK.

### Modelo principal distinto

La conversación principal puede seguir con un modelo ligero (por ejemplo, Sol Ligero) y lanzar solo la escucha en el hilo efímero del modelo con audio, devolviendo al usuario el texto resultante. Es la ruta con audio verificada. Iniciar el hilo con otro modelo y cambiar a uno con audio en `turn/start` solo se comprobó con texto.

Para el cambio manual, selecciona el modelo con audio en el selector de Codex para el turno de escucha y luego vuelve al anterior. Si el cliente no permite adjuntar WAV como audio nativo, usa `app-server` y `localAudio`. Una ruta pegada como texto, el JSON de `fl_mix` o un reporte de FFmpeg no entregan al modelo el audio.

## Verificación y límites (v0.1)

Verificado en Windows 11 con FL Studio Producer 26.1.1 (API 43) y Codex: lecturas, AUTO ORGANIZE, SMART ROUTING, SMART PLAYLIST PRO, SMART EXPORT (stems con **Separar pistas**), BEAT CHECK con FFmpeg externo y LISTEN AI con un modelo compatible con audio. `02 - INSTALAR.bat` no modifica AGENTS.md. Sustituye al ejecutar `<RAÍZ_LOCAL>` por la carpeta de instalación. Compatibilidad con ChatGPT Free: pendiente de validación. FL-MCP no carga plugins nuevos ni archivos de audio.

Basado en FL-MCP (Rtur2003/FL-MCP, MIT, commit 6ff7b1c7658881e5b43b70d278d69126778e8c6e). Créditos y licencias: `LICENSE` y `SISTEMA/licencias/ATRIBUCIONES.txt`.
