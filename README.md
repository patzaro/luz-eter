# luz-eter

Mi primer repositorio en GitHub. Aquí publico las aplicaciones que voy creando con IA, practicando **Vibe Coding**. Cada aplicación vive en su propia carpeta y, cuando incluye un `index.html`, se publica automáticamente con **GitHub Pages**.

🌐 **Sitio publicado:** <https://patzaro.github.io/luz-eter/>
📄 **Licencia:** MIT

---

## Propósito del repositorio

- Es mi primer repositorio de prueba. Lo uso para publicar las apps que creo con IA.
- Cada app se sube a una carpeta independiente, con su propio `README.md` cuando hace falta.
- El repositorio funciona además como sitio web estático en GitHub Pages.
- Algunos proyectos son experimentos o pruebas de comparación entre modelos de IA.

---

## Resumen de contenidos

| Carpeta | Qué contiene | Tecnología | Publicada |
|---------|--------------|------------|-----------|
| [`alarma_web`](alarma_web/README.md) | Alarma web con sonidos sintetizados y cuenta atrás | HTML + CSS + JS | No (falta `index.html`) |
| [`como-publicar-apps-en-github`](como-publicar-apps-en-github/README.md) | Guía interactiva para publicar apps en GitHub | HTML + CSS + JS | ✅ [Demo](https://patzaro.github.io/luz-eter/como-publicar-apps-en-github/) |
| [`equilibrio-simetrico-y-asimetrico`](equilibrio-simetrico-y-asimetrico/README.md) | Teoría y ejercicios de composición visual para 3.º ESO | HTML + CSS + JS | ✅ [Demo](https://patzaro.github.io/luz-eter/equilibrio-simetrico-y-asimetrico) |
| [`generador-de-números-aleatorios`](generador-de-números-aleatorios/README.md) | Generador de números aleatorios del 1 al 99 | HTML + CSS + JS | ✅ [Demo](https://patzaro.github.io/luz-eter/generador-de-números-aleatorios) |
| [`generador-de-sda-para-epva`](generador-de-sda-para-epva/README.md) | Generador de Situaciones de Aprendizaje para EPVA con IA | Vue 3 + Vite + Pinia + jsPDF | No (requiere build) |
| [`mi_radio`](mi_radio/README.md) | Gestor y reproductor de emisoras de radio | HTML + CSS + JS + hls.js | No (falta `index.html`) |
| [`mis_tareas`](mis_tareas/README.md) | Gestor de tareas con persistencia local | HTML + CSS + JS | ✅ [Demo](https://patzaro.github.io/luz-eter/mis_tareas/) |
| [`pregunta-a-gemini`](pregunta-a-gemini/README.md) | Tutorial y ejemplo para integrar Gemini con Apps Script | HTML + JS + Google Apps Script | No (requiere configurar la URL) |
| [`scripts-en-python`](scripts-en-python/README.md) | Scripts sueltos de Python | Python 3 | — |
| [`servidor_mcp`](servidor_mcp/README.MD) | Servidor MCP que expone un CSV de usuarios como herramientas | Python + MCP SDK + pandas | — |

---

## Estructura del repositorio

```
luz-eter/
├── README.md
├── LICENSE
├── alarma_web/
│   ├── alarma_web_deepseek_html_20261023_07389e.html
│   ├── alarma_claude_20261023.html
│   └── README.md
├── como-publicar-apps-en-github/
│   ├── index.html
│   └── README.md
├── equilibrio-simetrico-y-asimetrico/
│   ├── index.html
│   └── README.md
├── generador-de-números-aleatorios/
│   ├── index.html
│   ├── index.js
│   ├── index.css
│   ├── style.css
│   ├── metadata.json
│   └── README.md
├── generador-de-sda-para-epva/
│   ├── api/
│   │   ├── generar-narrativas.js
│   │   └── generar-desarrollo.js
│   ├── src/
│   │   ├── views/  (Step1 a Step4)
│   │   ├── stores/sdaStore.js
│   │   ├── router/index.js
│   │   ├── App.vue
│   │   └── main.js
│   ├── currículo_1_eso.md
│   ├── currículo_3_eso.md
│   ├── index.html
│   ├── package.json
│   └── vite.config.js
├── mi_radio/
│   ├── mi_radio_deepseek_2026.html
│   └── README.md
├── mis_tareas/
│   ├── index.html
│   └── README.md
├── pregunta-a-gemini/
│   ├── index.html
│   └── README.md
├── scripts-en-python/
│   ├── big_number_multiplier.py
│   ├── calcula_error.py
│   └── README.md
└── servidor_mcp/
    ├── main.py
    ├── usuarios.csv
    ├── requirements.txt
    └── README.MD
```

---

## Aplicaciones web

### ⏰ `alarma_web` — Alarma web

Aplicación de alarma ligera, sin dependencias y totalmente funcional en el navegador. Incluye **dos versiones creadas con el mismo prompt**, una por DeepSeek y otra por Claude, para poder compararlas.

**Características principales:**

- Reloj y fecha en vivo, con formato en español.
- Selector de hora y detección automática del día siguiente si la hora ya pasó.
- **Seis sonidos** sintetizados en tiempo real con la Web Audio API: beep clásico, digital, campana, sirena, melodía y despertar suave.
- Duración ajustable de 5 a 120 segundos y volumen de 0 a 100 %.
- Cuenta atrás en tiempo real y botón de cancelación.
- Pantalla completa al dispararse, con botón «Detener» y vibración en móviles compatibles.
- Diseño responsive, modo oscuro y accesible.
- Sin archivos de audio externos ni conexión a internet.

**Archivos:**

- `alarma_web_deepseek_html_20261023_07389e.html` — versión de DeepSeek.
- `alarma_claude_20261023.html` — versión de Claude.

**Cómo usarla:** abre cualquiera de los dos archivos HTML con doble clic. Si el sonido no funciona, sirve la carpeta con un servidor local:

```bash
python -m http.server 8000
```

> Para publicarla en GitHub Pages habría que renombrar o copiar uno de los HTML como `index.html`.

---

### 🚀 `como-publicar-apps-en-github` — Guía interactiva

Aplicación web de una sola página que explica, paso a paso, cómo subir un proyecto a GitHub y publicarlo con GitHub Pages.

**Características principales:**

- Guía de **8 pasos** con navegación por clics y botones «Anterior» / «Siguiente».
- Barra de progreso del avance.
- Bloques de código con botón para copiar comandos.
- Cajas de consejos y advertencias.
- Diseño responsive y animación final de felicitación.
- Creada con **Claude Sonnet 4** a partir de un único prompt.

**Demo:** <https://patzaro.github.io/luz-eter/como-publicar-apps-en-github/>

**Cómo usarla:** abre `index.html` directamente en el navegador; no necesita servidor ni dependencias.

---

### ⚖️ `equilibrio-simetrico-y-asimetrico` — Composición visual

Aplicación educativa sobre el equilibrio simétrico y asimétrico, dirigida a estudiantes de **3.º ESO**.

**Características principales:**

- Cinco pestañas: Introducción, Equilibrio Simétrico, Equilibrio Asimétrico, Práctica y Evaluación.
- Ejemplos visuales de simetría arquitectónica y distribución de pesos.
- **Laboratorio de composición** para arrastrar elementos y experimentar.
- Botones de ayuda: «Crear Simetría», «Crear Asimetría» y «Reiniciar».
- Quiz de tres preguntas con feedback inmediato.
- Diseño responsive y moderno, con gradientes y animaciones.
- Creada con **Claude Sonnet 4**.

**Demo:** <https://patzaro.github.io/luz-eter/equilibrio-simetrico-y-asimetrico>

**Cómo usarla:** abre `index.html` en el navegador.

---

### 🔢 `generador-de-números-aleatorios` — Números aleatorios

Aplicación sencilla creada en **Google AI Studio** que genera un número aleatorio entre 1 y 99 con una pequeña animación.

**Características principales:**

- Botón «Generate» para obtener un nuevo número.
- Animación de transición al cambiar el número.
- Interfaz minimalista con tipografía monoespaciada.
- Incluye `metadata.json` con el nombre y la descripción de la app.

**Demo:** <https://patzaro.github.io/luz-eter/generador-de-números-aleatorios>

**Cómo usarla:** abre `index.html` en el navegador o sírvela con un servidor estático. La app en sí no necesita clave de API; el `README.md` original conserva los pasos de AI Studio y la variable `GEMINI_API_KEY`.

---

### 🎓 `generador-de-sda-para-epva` — Situaciones de Aprendizaje

Herramienta para generar **Situaciones de Aprendizaje (SDA)** de Educación Plástica, Visual e Audiovisual (EPVA) adaptadas al currículo gallego de la LOMLOE.

**Flujo de uso (4 pasos):**

1. **Formulario:** saber básico, curso (1.º o 3.º ESO), contexto del grupo y número de sesiones.
2. **Narrativas:** la IA propone tres narrativas educativas y el usuario elige una.
3. **Desarrollo:** se genera una SDA completa con título, competencias, actividades, criterios de evaluación, indicadores, recursos y vinculación curricular.
4. **Descarga:** exportación del resultado a PDF con jsPDF.

**Características técnicas:**

- **Vue 3 + Vite**, con **Pinia** para el estado y **Vue Router** para la navegación.
- Endpoints serverless en `api/generar-narrativas.js` y `api/generar-desarrollo.js` que llaman a la API de Gemini.
- Currículo de referencia incluido en `currículo_1_eso.md` y `currículo_3_eso.md`.
- Exportación a PDF con **jsPDF**.

**Cómo ejecutarla:**

```bash
cd generador-de-sda-para-epva
npm install
npm run dev
```

Para compilar la versión de producción:

```bash
npm run build
```

> ⚠️ Los archivos de `api/` contienen marcadores de posición (`TU_CLAVE` / `TU_API_KEY`), no claves reales. Hay que sustituirlos por una clave de Gemini y desplegar las funciones en un entorno compatible (por ejemplo, Vercel). No conviene poner claves privadas en el frontend ni en el código.

---

### 📻 `mi_radio` — Emisoras de radio

Aplicación de un solo archivo para guardar y escuchar emisoras de radio en el navegador.

**Características principales:**

- Añadir emisoras con nombre y URL del stream.
- Guardado automático en `localStorage`, sin perder datos al cerrar.
- Buscador de emisoras.
- **Exportar e importar** la lista en formato `.json` para hacer copias de seguridad.
- Reproductor con play/pausa, detener y control de volumen.
- Soporte de streams directos **MP3, AAC y OGG**, y de **HLS (`.m3u8`)** mediante hls.js.
- Indicador de estado de reproducción.
- Creada con **DeepSeek**.

**Limitaciones:**

- En GitHub Pages (HTTPS) los streams deben ser también `https://`.
- Algunos servidores bloquean la reproducción por **CORS**; en ese caso no hay solución desde el HTML.

**Cómo usarla:** abre `mi_radio_deepseek_2026.html` con doble clic.

> Para publicarla en GitHub Pages habría que renombrar o copiar el archivo como `index.html`.

---

### ✅ `mis_tareas` — Gestor de tareas

Aplicación web sencilla para gestionar tareas, creada con **DeepSeek**.

**Características principales:**

- Añadir tareas y marcarlas como completadas.
- Eliminar tareas individuales y borrar las completadas.
- Filtros: todas, pendientes y completadas.
- Contador de tareas pendientes.
- Persistencia en `localStorage`, por lo que no se pierde nada al cerrar.
- Funciona sin conexión y en un único archivo `index.html`.

**Demo:** <https://patzaro.github.io/luz-eter/mis_tareas/>

**Cómo usarla:** abre `index.html` en cualquier navegador.

---

### 🤖 `pregunta-a-gemini` — Integrar Gemini en una web

Tutorial y ejemplo práctico para integrar el modelo **Gemini** en una aplicación web usando una clave API gratuita.

**Qué explica:**

1. Cómo obtener una clave API en Google AI Studio.
2. Cómo montar un **backend seguro con Google Apps Script**, guardando la clave en las propiedades del script y exponiendo una función `doPost(e)`.
3. Cómo llamar a ese backend desde el frontend con `fetch`.
4. Cómo mostrar la respuesta del modelo en la página.

**Archivos:**

- `README.md` — guía completa paso a paso, incluido el prompt utilizado.
- `index.html` — ejemplo de interfaz con un campo de pregunta y un área de respuesta.

**Cómo usarlo:**

1. Sigue los pasos del `README.md`.
2. Sustituye `TU_URL_DE_APPS_SCRIPT_AQUÍ` en `index.html` por la URL de tu implementación de Apps Script.
3. Abre `index.html` en el navegador.

> El ejemplo usa `gemini-2.5-flash-lite` y no funcionará hasta configurar la clave y la URL del backend.

---

## Scripts y servidores

### 🐍 `scripts-en-python`

Colección de scripts sueltos generados con IA. Se ejecutan desde la carpeta del script:

```bash
cd scripts-en-python
python3 nombre_del_script.py
```

| Script | Qué hace |
|--------|----------|
| `big_number_multiplier.py` | Multiplica dos números de cualquier tamaño. Funciona de forma interactiva y se cierra escribiendo `salir`. |
| `calcula_error.py` | Calcula el error relativo porcentual entre un valor de referencia y un valor a comparar. Pensado para enteros muy grandes y acepta puntos, comas o espacios como separadores. |

---

### 🧩 `servidor_mcp` — Servidor MCP con FastMCP

Servidor **MCP (Model Context Protocol)** real, creado con **GitHub Copilot** y adaptado para usar el SDK oficial de Python (`FastMCP`). Expone el archivo `usuarios.csv` como herramientas que cualquier cliente MCP (Claude Desktop, OpenCode, LangChain…) puede usar.

**Herramientas:**

| Herramienta | Descripción |
|-------------|-------------|
| `buscar_usuario(nombre)` | Busca un usuario por nombre en `usuarios.csv` (sin distinguir mayúsculas) y devuelve su edad y ciudad. |
| `listar_usuarios()` | Devuelve todos los usuarios registrados. |
| `agregar_usuario(nombre, edad, ciudad)` | Añade un usuario nuevo al CSV; rechaza nombres repetidos y edades fuera de 1–129. |

**Cómo instalarlo y ejecutarlo:**

```bash
cd servidor_mcp
py -m pip install -r requirements.txt
py main.py
```

El servidor usa el transporte **stdio**: debe lanzarlo un cliente MCP. Si lo ejecutas a mano, el proceso se queda esperando mensajes JSON-RPC (es normal).

**Conectarlo a OpenCode** (`opencode.json`):

```json
{
  "mcp": {
    "usuarios-csv": {
      "type": "local",
      "command": ["py", "servidor_mcp/main.py"],
      "enabled": true
    }
  }
}
```

El `README.MD` de la carpeta incluye también la configuración para Claude Desktop y ejemplos de uso.

**Posibles mejoras:** añadir `actualizar_usuario` y `eliminar_usuario`, exponer el CSV como *resource* MCP o sustituirlo por SQLite.

---

## Publicar una app en GitHub Pages

El repositorio está preparado para servir cada carpeta como una app independiente:

1. Cada aplicación debe tener un `index.html` en su carpeta.
2. En GitHub, ve a **Settings → Pages** y selecciona la rama y la carpeta raíz como origen.
3. La app quedará disponible en `https://patzaro.github.io/luz-eter/<nombre-de-la-carpeta>/`.

Apps publicadas actualmente:

- <https://patzaro.github.io/luz-eter/como-publicar-apps-en-github/>
- <https://patzaro.github.io/luz-eter/equilibrio-simetrico-y-asimetrico>
- <https://patzaro.github.io/luz-eter/generador-de-números-aleatorios>
- <https://patzaro.github.io/luz-eter/mis_tareas/>

> Las carpetas `alarma_web` y `mi_radio` todavía no tienen `index.html`, y `generador-de-sda-para-epva` necesita compilarse con `npm run build` antes de poder publicarse.

---

## Cómo ejecutar los proyectos

| Proyecto | Comando / forma de uso |
|----------|------------------------|
| Apps HTML autocontenidas | Abrir el `.html` con doble clic o `python -m http.server 8000` |
| `generador-de-números-aleatorios` | Abrir `index.html` o servir la carpeta |
| `generador-de-sda-para-epva` | `npm install` y `npm run dev` |
| Scripts de Python | `python3 nombre_del_script.py` |
| `servidor_mcp` | `py -m pip install -r requirements.txt` y `py main.py` |

Requisitos habituales:

- Un navegador moderno para las apps web.
- **Node.js** para el generador de SDA.
- **Python 3** para los scripts y el servidor MCP.
- Conexión a internet solo para las apps que llaman a APIs externas o reproducen streams.

---

## Créditos y herramientas de IA

Este repositorio es un cuaderno de experimentos con distintas herramientas de IA:

- **Claude Sonnet 4:** guía de publicación en GitHub y app de equilibrio simétrico/asimétrico.
- **DeepSeek:** alarma web, mi radio y mis tareas.
- **Google AI Studio / Gemini:** generador de números aleatorios, ejemplo de integración con Gemini y generador de SDA.
- **GitHub Copilot:** servidor MCP con FastMCP.

Cada carpeta incluye su propio `README.md` con más detalles sobre el prompt, el proceso de creación o las limitaciones de cada app.

---

## Licencia

Este proyecto se distribuye bajo la **Licencia MIT**. Consulta el archivo [`LICENSE`](LICENSE) para más detalles.

Copyright (c) 2025 patzaro.
