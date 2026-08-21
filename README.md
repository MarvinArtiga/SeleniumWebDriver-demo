# Selenium Demo - Formulario de Login

## Descripción general

Selenium Demo - Formulario de Login es una aplicación pedagógica diseñada para practicar pruebas automatizadas con Selenium y pytest. Incluye un formulario de login simple construido con Vite, completamente dockerizado, y un conjunto de pruebas que generan un reporte profesional en formato .docx.

## Objetivo

El proyecto tiene como objetivo principal apoyar el aprendizaje práctico de las siguientes actividades:


- Realizar pruebas automatizadas de interfaz (UI Testing) con Selenium
- Generar reportes de resultados en formato Word (.docx)

## Casos de prueba

| Caso de prueba | Descripción |
| --- | --- |
| Prueba positiva | Login exitoso con credenciales válidas |
| Prueba negativa | Login fallido con credenciales incorrectas |

## Estructura del proyecto

### Raíz del proyecto

| Elemento | Descripción |
| --- | --- |
| src/ | Código fuente del frontend |
| index.html | Archivo principal de la aplicación |
| package.json | Configuración del proyecto frontend |
| vite.config.js | Configuración de Vite |
| Dockerfile.dev | Archivo de configuración para Docker del entorno de desarrollo |
| docker-compose.yml | Orquestación del frontend con Docker |
| .dockerignore | Exclusiones para Docker |

### Directorio de pruebas

| Elemento | Descripción |
| --- | --- |
| test_login.py | Casos de prueba |
| conftest.py | Configuración y generación del reporte |
| pyproject.toml | Configuración del proyecto Python |
| uv.lock | Archivo de lock de dependencias |
| reporte_pruebas.docx | Archivo generado automáticamente |

## Requisitos previos

Para ejecutar este proyecto de forma correcta, es necesario contar con las siguientes herramientas instaladas en el equipo:

| Herramienta | Uso | Obligatorio | Instalación |
| --- | --- | --- | --- |
| Docker Desktop | Ejecutar el frontend a través de Docker Compose | Sí | [Descargar Docker Desktop](https://www.docker.com/products/docker-desktop/) |
| Python 3.12+ | Ejecutar la automatización con Selenium y pytest | Sí | [Descargar Python para Windows](https://www.python.org/downloads/windows/) |
| uv | Gestionar dependencias de Python | Sí | [Instalar uv](https://docs.astral.sh/uv/getting-started/installation/) |
| Google Chrome | Necesario para que Selenium funcione | Sí | [Descargar Google Chrome](https://www.google.com/chrome/) |

> No es necesario tener Node.js instalado, ya que el frontend se ejecuta completamente dentro de Docker.

### Requisitos de entorno

Este proyecto requiere:

- Docker Desktop instalado y en ejecución para poder usar `docker compose`
- Python instalado para ejecutar las pruebas con Selenium
- uv instalado para sincronizar y gestionar dependencias del entorno de pruebas
- Google Chrome disponible en el sistema para que Selenium pueda ejecutar pruebas en modo headless

### Instalación recomendada en Windows

#### 1. Docker Desktop

Si no cuenta con Docker Desktop instalado, puede descargarlo desde la siguiente URL:

- [Docker Desktop](https://www.docker.com/products/docker-desktop/)

Una vez instalado, inicie Docker Desktop y asegúrese de que el servicio de Docker esté ejecutándose antes de levantar el proyecto.

#### 2. Python

Para instalar Python en Windows:

- Descargue el instalador oficial desde: [Python para Windows](https://www.python.org/downloads/windows/)
- Durante la instalación, marque la opción "Add Python to PATH"
- Verifique la instalación ejecutando:

```powershell
python --version
```

#### 3. uv

La forma recomendada en Windows es instalar uv con PowerShell:

```powershell
irm https://astral.sh/uv/install.ps1 | iex
```

También puede instalarlo con pip si lo prefiere:

```powershell
py -m pip install --user uv
```

Luego, verifique la instalación:

```powershell
uv --version
```

Si el comando `uv` no se reconoce, asegúrese de agregar la ruta de instalación de Python o de `uv` al PATH del sistema.

## Credenciales

| Campo | Valor |
| --- | --- |
| Usuario | admin |
| Contraseña | 123456 |

## Configuración y ejecución

### 1. Clonar el repositorio

```bash
git clone <url-del-repositorio>
cd selenium-demo
```

### 2. Levantar el frontend

```bash
docker compose up --build
```

La aplicación queda disponible en:

```text
http://localhost:5173
```

Para detener la aplicación:

```bash
docker compose down
```

### 3. Ejecutar las pruebas

```bash
cd tests
uv sync
uv run pytest -v
```

### Resultado esperado

Ambas pruebas deben pasar con estado `PASSED` y se debe generar el archivo `reporte_pruebas.docx`.

## Comandos útiles

| Acción | Comando |
| --- | --- |
| Levantar el frontend | `docker compose up --build` |
| Detener el frontend | `docker compose down` |
| Ejecutar las pruebas | `cd tests && uv run pytest -v` |
| Instalar o actualizar dependencias de pruebas | `cd tests && uv sync` |

## Tecnologías

### Frontend

- Vite
- HTML
- CSS
- JavaScript (Vanilla)
- Docker

### Pruebas

- Python 3.12+
- Selenium
- pytest
- python-docx
- uv

## Notas importantes

- El frontend debe estar corriendo antes de ejecutar las pruebas.
- Las pruebas se ejecutan en modo headless (sin abrir el navegador visualmente).
- El reporte .docx se sobrescribe cada vez que se ejecutan las pruebas.

## Reporte generado

El archivo de reporte se ubicará en:

```text
tests/reporte_pruebas.docx
```

El reporte incluye:

- Fecha y hora de ejecución
- Resumen de resultados (exitosas / fallidas)
- Estado general de las pruebas
- Detalle de cada caso de prueba

## Resumen ejecutivo

Este proyecto permite practicar de manera integral el ciclo de desarrollo de pruebas automatizadas para aplicaciones web: preparación del entorno, ejecución del frontend en Docker, automatización de pruebas con Selenium y pytest, y generación de un informe profesional en formato Word para documentar los resultados.
