# BÚHO FL CONNECT 2.0 · COMMUNITY EDITION

Control local de FL Studio y análisis de picos para Windows x64. El analizador funciona sin cuenta, API de pago ni conexión a internet. Podés usarlo con doble clic o desde un cliente MCP.

## Puesta en marcha

1. Descomprimí toda la carpeta en una ruta corta y con permiso de escritura. Por ejemplo, dentro de Documentos. Usá una carpeta nueva y conservá tu instalación anterior. No ejecutes los archivos desde el ZIP.
2. Comprobá que tenés FL Studio, Edge o Chrome y un puerto MIDI virtual bidireccional. Con [loopMIDI](https://www.tobias-erichsen.de/software/loopmidi.html), creá el puerto **BUHO_FL_CONNECT** y dejá el programa abierto. Consultá sus [condiciones de uso](https://www.tobias-erichsen.de/software.html) antes de usarlo comercialmente. El cable virtual se instala por separado.
3. Abrí **02 - INSTALAR.bat**. Se reutiliza Python 3.12 x64 si está disponible o se instala la copia incluida para tu usuario. El instalador prepara el entorno local, comprueba el navegador, copia el controlador MIDI y crea la configuración MCP de esta carpeta. Si encuentra un controlador o una configuración diferente, te ofrece respaldar y reemplazar el archivo. Si elegís que no, la instalación queda pendiente.
4. Reiniciá FL Studio. En **F10 → MIDI**, activá la entrada BUHO_FL_CONNECT y elegí **FL MCP** como controlador. Asigná el mismo puerto libre en entrada y salida, por ejemplo 43. Si cambiaste la carpeta de datos de FL, copiá la carpeta del controlador de SISTEMA/DEPENDENCIAS/controlador a Settings/Hardware de tu carpeta de datos y reiniciá FL.
5. Abrí un solo proyecto, cerrá los diálogos y ejecutá **03 - VERIFICAR.bat**. Después hacé doble clic en **05 - MIX ANALYZER.bat**.

No muevas la carpeta después de instalar. Si necesitás otra ubicación, descomprimí allí una copia limpia y repetí la instalación.

## Analizar con MCP

Abrí la carpeta descomprimida como proyecto en Codex, revisá y habilitá su configuración local y reiniciá la sesión para cargarla. Pedí «Ejecutá buho_mix_analyzer y abrí el informe». En otros clientes usá el comando, los argumentos y las variables generados en `.codex/config.toml` con transporte stdio y un tiempo de espera de al menos 180 segundos. No compartas esa configuración generada.

```json
{"name":"buho_mix_analyzer","arguments":{"abrir":true}}
```

Con **abrir** en falso se generan los mismos archivos sin abrir el navegador visible. El servidor devuelve la ruta local y la cantidad de consultas. Un cliente conectado puede enviar esos datos a su proveedor. Para trabajar exclusivamente en local usá el lanzador de doble clic.

## Qué se mide

Seleccioná el pasaje en FL y reproducilo antes de analizar. Si el transporte estaba detenido, el analizador lo inicia y al finalizar solicita detenerlo. Esto puede cambiar la posición. No graba audio, no guarda el FLP ni ajusta la mezcla. No cambies de proyecto ni inicies la grabación durante la prueba. Evitá ejecutar dos servidores contra el mismo puerto a la vez.

Se consultan los medidores durante 30 segundos, además del tiempo para el inventario y las exportaciones. La frecuencia depende del equipo. Con más de 64 pistas se alternan grupos. El Master usa la lectura lineal máxima de ambos lados. Los inserts usan la curva estimada de FL-MCP. No equivale a medición continua ni a True Peak. Los umbrales iniciales son −3 dBFS para aviso y más de 0 para crítico.

Cada ejecución crea una carpeta nueva en **Informes** con el dashboard HTML autónomo, un PNG de 1920 × 1080, otro de 1080 × 1920, las lecturas JSON y el diagnóstico TXT. En el HTML podés elegir pista, ordenar, filtrar alertas, cambiar umbrales y colores o descargar la vista en PNG. Los archivos contienen datos de la sesión. Mantenelos privados salvo que quieras compartirlos.

## Funciones anteriores

Se conservan FL-MCP 0.6.0, las cuatro herramientas habilitadas en la edición anterior y las rutinas de Auto Organize, Smart Mixer Pro, Smart Playlist Pro, Smart Export, Beat Check y Listen AI. Consultá **04 - COMANDOS BUHO.txt** y **AGENTS.md**. Algunas rutinas necesitan intervención en FL Studio. Trabajá con copias para las operaciones de edición.

Beat Check usa FFmpeg y ffprobe opcionales. Listen AI requiere un cliente y un modelo con entrada de audio y puede enviar audio al proveedor. Estos requisitos no se aplican al analizador de picos.

## Compatibilidad y distribución

Probado con Windows x64, FL Studio 26.1.1, API 43, Python 3.12 y Chrome. Edge es una alternativa prevista. La compatibilidad con otros entornos queda pendiente. El instalador utiliza Windows PowerShell, disponible en Windows, sin ejecutar scripts PS1. No hace falta Node.js, Playwright ni el entorno de Codex para generar informes.

Si falla la conexión, verificá que el puerto esté abierto, que FL MCP figure en la entrada y que coincidan los números de puerto. Si el navegador falla, actualizá Chrome o Edge y comprobá los permisos de escritura. Si falla la verificación de archivos, extraé de nuevo el paquete original.

El ZIP de GitHub incluye el instalador de Python en tres partes. Al ejecutar **02 - INSTALAR.bat** se reúnen en tu equipo y se comprueba el SHA-256 original antes de instalar. Conservá las tres partes en la carpeta. Para distribuir, usá exclusivamente el ZIP limpio. No subas instalaciones en uso, configuraciones generadas, proyectos ni informes. El archivo SHA256SUMS.txt de la raíz corresponde a los archivos tal como se descargan de GitHub, antes de instalar. Las dependencias se verifican además durante la instalación.

El código propio se publica bajo MIT. FL-MCP se distribuye como wheel original con su licencia y avisos. Consultá LICENSE, SISTEMA/licencias y SISTEMA/DEPENDENCIAS/LICENCIAS_PYTHON.txt. Python y las bibliotecas conservan sus licencias. FL Studio, los controladores MIDI virtuales externos, los navegadores y los clientes de IA se obtienen por separado. Proyecto independiente de Image-Line y OpenAI.
