<p align="center">
  <a href="https://github.com/buhorecords1-prog/BUHO-FL-CONNECT/releases/download/v2.0.0/BUHO_FL_CONNECT_2.0_Windows_x64.zip"><img src="./buho-connect-2.0.png" alt="BÚHO FL CONNECT 2.0 con Mix Analyzer" width="660"></a>
</p>

# BÚHO FL CONNECT 2.0 · Community Edition

## [⬇ Descargar BÚHO FL CONNECT 2.0 para Windows x64](https://github.com/buhorecords1-prog/BUHO-FL-CONNECT/releases/download/v2.0.0/BUHO_FL_CONNECT_2.0_Windows_x64.zip)

**Un solo ZIP** · [Guía de instalación](./GUIA.md) · [Verificar archivos](./SHA256SUMS.txt)

Conectá FL Studio con Codex o abrí **Mix Analyzer** con doble clic para revisar los picos de tu mezcla. El análisis local funciona sin cuenta de IA, sin subir la canción y sin API de pago.

## Arranque rápido en Windows x64

1. Extraé el ZIP completo en una carpeta nueva y con permiso de escritura. Si venís de la v0.1, conservá tu instalación anterior. No muevas la carpeta nueva después de instalar.
2. Abrí tu cable MIDI virtual y creá el puerto `BUHO_FL_CONNECT`. Si usás [loopMIDI](https://www.tobias-erichsen.de/software/loopmidi.html), dejalo abierto. El cable se instala por separado. Necesitás FL Studio y Chrome o Edge.
3. Ejecutá **02 - INSTALAR.bat**. El instalador prepara Python 3.12 x64, las dependencias, el controlador y la configuración local de MCP. Reúne y verifica automáticamente las tres partes del instalador de Python. Si encuentra una configuración distinta, te ofrece respaldarla antes de reemplazarla.
4. Reiniciá FL Studio. En **F10 → MIDI** activá la entrada `BUHO_FL_CONNECT`, elegí **FL MCP** como controlador y asigná el mismo número de puerto libre a la entrada y a la salida.
5. Abrí un solo proyecto, cerrá los cuadros de diálogo y ejecutá **03 - VERIFICAR.bat**. Reproducí la parte más cargada y abrí **05 - MIX ANALYZER.bat**.

Para usar Codex, abrí la carpeta que contiene `02 - INSTALAR.bat` como proyecto, revisá y habilitá su configuración MCP local y reiniciá la sesión. Elegí una sola vía de análisis por vez.

## Prompt del Reel

```text
Usá buho_mix_analyzer para analizar los picos de mi mezcla durante 30 segundos.
Abrí el informe interactivo y explicame qué canales revisar y por qué.
No modifiques ni guardes mi proyecto.
```

## Cómo leer el informe

El analizador consulta los medidores durante 30 segundos. Después genera un panel HTML interactivo, dos PNG, los datos JSON y un diagnóstico TXT en una carpeta nueva dentro de `Informes`. Si el transporte estaba detenido, inicia la reproducción y pide detenerla al terminar. La posición puede cambiar.

- **Master** muestra el mayor pico observado en ambos canales. Los picos de los inserts son estimaciones.
- **Aviso** desde −3 dBFS. Es una referencia configurable. Una alerta por sí sola no implica distorsión.
- **Alcance** limitado al pasaje medido. La lectura de picos no mide LUFS, True Peak ni balance tonal. No graba audio ni ajusta la mezcla.

La captura se procesa en tu PC. Los informes incluyen datos del proyecto. Si usás un cliente de IA, puede enviar los resultados de la herramienta a su proveedor. Para mantener todo en tu equipo, usá el lanzador local.

## Más herramientas

La carpeta incluye comandos para organizar el Channel Rack, armar buses, ordenar la Playlist y exportar stems. Usá copias para editar proyectos. Beat Check requiere FFmpeg y ffprobe externos. Listen AI requiere un modelo con entrada de audio. La compatibilidad directa con ChatGPT Free está pendiente de validación.

Consultá `01 - LEER PRIMERO.txt`, `04 - COMANDOS BUHO.txt` y la [guía completa](./GUIA.md). Para informar un problema, [abrí un issue](https://github.com/buhorecords1-prog/BUHO-FL-CONNECT/issues) con tu versión de Windows, FL Studio y el paso que falló. Omití rutas personales, proyectos y configuraciones privadas.

## English

**Búho FL Connect 2.0** connects FL Studio to Codex and includes a standalone peak analyzer for Windows x64. Extract the full package to a fresh folder, create the virtual MIDI port `BUHO_FL_CONNECT`, run **02 - INSTALAR.bat** and restart FL Studio. In MIDI settings, select **FL MCP** for the enabled input and match the input and output port numbers. Run **03 - VERIFICAR.bat**, play your session and open **05 - MIX ANALYZER.bat**. Chrome or Edge is required. The local analyzer measures peaks for 30 seconds without uploading audio. Insert levels are estimates.

## Créditos y soporte

Código propio de Búho Records bajo MIT. Incluye [FL-MCP](https://github.com/Rtur2003/FL-MCP) 0.6.0 de Hasan Arthur Altuntas, bajo MIT. Consultá `LICENSE` y `SISTEMA/licencias` en el paquete. Los componentes de terceros conservan sus respectivas licencias. Proyecto independiente de Image-Line y OpenAI.

[Instagram de Búho Records](https://www.instagram.com/buhorecords1/) · [Versión anterior v0.1.0](https://github.com/buhorecords1-prog/BUHO-FL-CONNECT/releases/tag/v0.1.0) · buhorecords1@gmail.com
