# Revisor de Proyectos y Tareas

Gestor personal de proyectos y tareas, instalable como app (PWA) en el PC (Chrome) y en Android.

**App:** https://carlosmera10.github.io/revisor-tareas/

## Qué hace

- **Proyectos y tareas** con prioridades, etiquetas, sub-tareas, fecha y hora, avisos y notas con formato.
- **Estados**: En proceso, Pausada y Finalizada. Una pausada puede llevar «Retomar el día»: esa fecha vuelve a «Hoy» y avisa. Además, la marca aparte «En espera de…» para lo que depende de otra persona (vuelve a «Hoy» el día de reclamar).
- **Las finalizadas, siempre al final** de la lista, sea cual sea el orden elegido.
- **Vistas**: Hoy, Mañana, Próximos 7 días, Calendario (mes/semana en el PC; semana + día en el móvil), En espera y cada proyecto, en lista o Kanban.
- **Vista compacta en el móvil**: cada tarea en una línea (título, fecha y punto de prioridad); se despliega al tocarla. El botón junto a «Filtros» cambia entre compacta y normal.
- **Planificador** (tecla `P`): repasa las tareas en proceso como tarjetas, de la fecha más antigua a la más lejana.
- **Añadir escribiendo en español** (teclas `Q` / `N`): entiende fechas, horas, repeticiones, `#proyecto`, `@etiqueta` y `!alta` / `!urgente`.
- **Repetitivas**: al completarlas, la misma tarea pasa a su siguiente fecha.
- **Sub-tareas plegables**: en la tarjeta y en la ficha, pulsando su título. La elección es de cada dispositivo.
- **Pegar tareas con sub-tareas**: un bloque «Título + `- [ ]` sub-tareas» pegado en «Añadir tarea» (o con Ctrl+V fuera de los campos) abre la ficha rellena; varios bloques crean varias tareas. En la ficha, varias líneas pegadas en «Añade una sub-tarea» crean una sub-tarea por línea.
- **Archivo**: las finalizadas se archivan solas y la app recuerda revisarlas pasados 1, 3 o 6 meses.
- **Papelera**: lo borrado (tareas, proyectos y tareas del archivo) se guarda 30 días, se sincroniza y se puede restaurar.
- **Fijadas**: con la chincheta, una tarea sale resaltada arriba de su proyecto y en «Hoy» (grupo «Fijadas»), aunque no tenga fecha.
- **Secciones**: dividen un proyecto en partes plegables. Las tareas se pasan arrastrando, desde la ficha o escribiendo `/Sección`. El Kanban puede tener columnas por estado o por sección; en el ordenador, si no caben, se recorre con las flechas ‹ ›, las teclas ← →, arrastrando el fondo o llevando una tarjeta al borde.
- **Vista Lista o Kanban**: se recuerda por separado en el ordenador y en el móvil.
- **Concentración (solo PC, tecla `F`)**: temporizador por tarea con un árbol que crece, sin penalizar. Guarda el tiempo trabajado aunque termines antes, lo suma por tarea y proyecto, y exporta las sesiones a Excel. Tiene también un cronómetro libre que, al terminar, reparte el tiempo en pomodoros. Con Chrome o Edge de escritorio, el temporizador se puede ver en una **ventana flotante** siempre encima de las demás aplicaciones. Estos datos no se sincronizan.
- **Correos a tareas (solo PC)**: soltar un `.msg` de Outlook o un `.eml`, o pegar un correo, crea la tarea.
- **Buscador en todo**, selección múltiple, mover y duplicar, deshacer (`Ctrl+Z`), modo oscuro y barra lateral plegable.
- **Enviar a Habitica** desde la ficha, con dificultad, plazo y recordatorios para la app móvil.
- **Avisos** con la app abierta (también minimizada), con botones **Hecha** y **Aplazar 1 h** (o **Retomar** y **Ya ha respondido**). Con la app cerrada no es posible en Android sin un servidor de envío.
- **Número en el icono** de la app instalada en el PC: tareas de hoy y vencidas (mientras la app está abierta; Android no lo admite).

## Instalación

- **PC (Chrome)**: abre la dirección de arriba y pulsa «Instalar app» en la barra lateral (o el icono de instalar de la barra de direcciones).
- **Android (Chrome)**: menú ⋮ → «Añadir a pantalla de inicio» → «Instalar».
- Abrir el archivo desde el disco (`file://`) no permite instalarla ni usar notificaciones: usa siempre la dirección publicada.

## Dónde se guardan los datos

- En **IndexedDB** del navegador (`revisorTareas_db`), sin el límite de ~5 MB de `localStorage`. Los datos de versiones anteriores se migran solos la primera vez, sin borrar nada de golpe (las claves antiguas se limpian pasado un día).
- Los ajustes de la interfaz y los de sincronización de cada dispositivo van en `localStorage` con claves propias (`revisorGeneral_v9_*`).
- Usa «Exportar» para hacer copias de seguridad en un archivo JSON.
- **Copia automática (solo PC)**: en «Ajustes y avisos» → «Copias de seguridad» → «Elegir carpeta», la app guarda `revisor-auto-AAAA-MM-DD.json` con la frecuencia elegida mientras está abierta, conserva las últimas 10, 30 o 90 y no toca otros archivos. Chrome puede volver a pedir permiso tras reiniciarse. El archivo no va cifrado y se recupera con «Importar».

## Sincronizar el PC y el móvil

En **Ajustes y avisos → Sincronización** (con los pasos para crear el token dentro de la propia pantalla):

1. Crea un token de GitHub *fine-grained* con un único permiso de cuenta: **Gists: Read and write**.
2. Pégalo, elige una contraseña de cifrado (mínimo 8 caracteres, la misma en todos los dispositivos) y pulsa **Activar sincronización**.
3. Repite en el otro dispositivo con el mismo token y la misma contraseña.

Cómo funciona:

- Los datos se guardan en un **Gist secreto** de tu cuenta, **cifrados** en el navegador (PBKDF2-SHA256 de 600 000 vueltas + AES-GCM de 256 bits, con compresión previa). GitHub solo ve un texto ininteligible. Si pierdes la contraseña, esa copia no se puede recuperar (los datos de cada dispositivo siguen intactos).
- El token y la contraseña se guardan **solo en el `localStorage` de cada dispositivo**.
- Se sincroniza al abrir la app, unos segundos después de cada cambio, al volver a la app o recuperar la conexión, y cada 3 minutos.
- **Fusión elemento a elemento**: cada tarea, proyecto, etiqueta y entrada del archivo lleva su fecha de modificación (`updatedAt`) y en cada uno gana la versión más reciente. Los borrados se anotan (`deleted`, durante 180 días) para que no reaparezcan.
- **No se sincronizan** los ajustes, el orden de proyectos y tareas ni la interfaz. Sí se sincronizan el archivo y la papelera. Un dispositivo recién estrenado adopta lo que hay en GitHub sin añadir un proyecto vacío.
- Si algo falla (token caducado o sin permiso, contraseña incorrecta…), aparece un aviso y un punto rojo en «Ajustes y avisos»; la sincronización queda en pausa hasta que lo corrijas y pulses «Sincronizar ahora».
- El Gist conserva el historial de versiones: si borras algo por error y ya se ha propagado, se puede recuperar desde la página del Gist en GitHub.
- **Respaldo manual**: «Enviar al otro dispositivo» genera un archivo; en el otro, «Importar» ofrece **fusionarlo** con lo que ya hay (o sustituirlo todo).

## Enviar a Habitica

En la ficha, el botón **Habitica** guarda la tarea y crea (o actualiza) un To-Do en Habitica con el título, el plazo, la dificultad, las sub-tareas (como lista de comprobación) y los recordatorios que elijas. Las notas solo se copian si marcas «Copiar las notas». Al actualizar, la lista de Habitica se sustituye por la de Revisor.

- **Conexión**: «Ajustes y avisos» → «Habitica», con el ID de usuario y el token de API. Se guardan **solo en el `localStorage` de cada dispositivo** (`revisorGeneral_v9_habitica`) y no entran en las copias ni en la sincronización.
- **Dificultad**: se propone según la prioridad (Normal → Fácil, Alta → Intermedia, Urgente → Difícil).
- **Recordatorios**: solo los hace sonar la app móvil de Habitica. La de Android no recibe un envío del servidor: los programa al arrancar con la tarea ya descargada, así que tras enviar hay que abrirla, cerrarla del todo y abrirla otra vez (o abrir el To-Do y guardarlo).
- **Sin enlace continuo**: completar o cambiar la tarea aquí no cambia Habitica hasta pulsar de nuevo el botón.

## Publicación

Se sirve con GitHub Pages desde la rama `main`, carpeta `/ (root)`. Archivos: `index.html`, `sw.js`, `app.webmanifest`, `icon-192.png`, `icon-512.png`, `atajos/` y `fuentes/` (tipografía Public Sans, licencia OFL). Si cambia `sw.js`, hay que subir antes el número de `CACHE`.

## Seguridad

Todas las apps de `carlosmera10.github.io` comparten el mismo `localStorage`, así que esta tiene que ser segura también por las demás.

- **Política de seguridad (CSP)** en la etiqueta `<meta>` de `index.html`: solo se ejecutan los dos scripts propios (por su huella SHA-256) y solo se puede conectar con `api.github.com`, `gist.githubusercontent.com` (sincronización) y `habitica.com`. Nada de Google ni de otros terceros: la tipografía va en `fuentes/`.
- **Cada vez que cambie algo dentro de un `<script>` de `index.html`** hay que recalcular las huellas, o la app no arrancará:
  `python3 herramientas/actualizar-csp.py`
- **Prueba de seguridad** (XSS, enlaces, CSP, conexiones, claves de `localStorage`, secretos en copias e historial, CSV):
  `pip install playwright && python3 pruebas/prueba-seguridad.py`
- GitHub ejecuta la prueba sola en cada cambio (pestaña **Actions → Prueba de seguridad**). Para lanzarla a mano: **Actions → Prueba de seguridad → Run workflow → Run workflow**.
- Textos de fuera (notas, correos, importaciones, sincronización) se muestran siempre como texto; las notas pasan por `parseMD`, que escapa todo antes de dar formato. Enlaces: solo `http`, `https` y `mailto`.
- Solo usa claves propias de `localStorage` (`revisorGeneral_…`) y nunca lee las de otras apps.
