# Servidor MCP de usuarios (FastMCP + CSV)

Servidor **MCP (Model Context Protocol)** real, escrito con el SDK oficial de Python
(`FastMCP`), que expone el archivo `usuarios.csv` como un conjunto de herramientas que
cualquier asistente compatible con MCP puede usar.

Creado originalmente con GitHub Copilot como API REST con FastAPI y convertido a MCP.

## Qué expone

| Herramienta | Qué hace |
|---|---|
| `buscar_usuario(nombre)` | Busca un usuario por nombre (sin distinguir mayúsculas) y devuelve su edad y ciudad. |
| `listar_usuarios()` | Devuelve todos los usuarios registrados. |
| `agregar_usuario(nombre, edad, ciudad)` | Añade un usuario nuevo al CSV; rechaza nombres repetidos y edades fuera de 1–129. |

Los errores (usuario inexistente, nombre duplicado, CSV mal formado…) se devuelven como
errores de herramienta, de modo que el cliente MCP puede mostrarlos al modelo.

## Datos

`usuarios.csv` es la fuente de datos y tiene tres columnas:

```csv
nombre,edad,ciudad
francisco,30,A Estrada
laura,25,Vigo
ana,40,Santiago
Ana María,55,Ourense
```

El servidor localiza el CSV junto a `main.py`, así que funciona aunque se arranque desde
otra carpeta.

## Instalación

```bash
cd servidor_mcp
py -m pip install -r requirements.txt
```

## Ejecución manual

```bash
py main.py
```

Usa el transporte **stdio**: el proceso se queda esperando mensajes JSON-RPC por la
entrada estándar. Es normal que parezca que "no hace nada"; lo habitual es lanzarlo desde
el cliente MCP, no a mano.

## Conectarlo a un cliente MCP

### Claude Desktop

Edita `claude_desktop_config.json` y añade (con la ruta absoluta a `main.py`):

```json
{
  "mcpServers": {
    "usuarios-csv": {
      "command": "py",
      "args": ["C:\\ruta\\completa\\luz-eter\\servidor_mcp\\main.py"]
    }
  }
}
```

### OpenCode

En `opencode.json`:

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

Reinicia el cliente y el servidor aparecerá con sus tres herramientas disponibles.

## Ejemplos de uso

Una vez conectado, puedes pedirle al asistente:

- «Busca al usuario Laura y dime dónde vive.»
- «¿Qué usuarios hay registrados?»
- «Añade a Marta, 28 años, de Lugo.»

## Estructura

```
servidor_mcp/
├── main.py           # servidor MCP (FastMCP)
├── usuarios.csv      # fuente de datos
├── requirements.txt  # dependencias
└── README.MD
```

## Siguientes pasos posibles

- Añadir herramientas `actualizar_usuario` y `eliminar_usuario`.
- Exponer el CSV como *resource* MCP además de como herramientas.
- Sustituir el CSV por SQLite o una API externa.
- Validar con `mcp dev main.py` (MCP Inspector) antes de conectar el cliente.
