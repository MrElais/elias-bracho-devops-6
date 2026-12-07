# Sistema de Catálogo de Documentos - Proyecto DevOps

**Autor:** Elias Bracho  
**Proyecto:** DevOps 6  
**Repositorio:** [GitHub - elias-bracho-devops-6](https://github.com/MrElais/elias-bracho-devops-6)

## 1. Descripción del proyecto

Este proyecto implementa una solución web de catálogo de documentos utilizando una arquitectura multicomponente basada en contenedores Docker.

La solución está compuesta por dos servicios principales:

- **Frontend:** utiliza Nginx Alpine para servir la interfaz web y actuar como proxy inverso hacia la API.
- **API:** desarrollada con Python y Flask, proporciona información simulada sobre documentos mediante endpoints HTTP.

Ambos servicios se comunican mediante una red interna de Docker Compose, permitiendo separar las responsabilidades de presentación y procesamiento de información.

## 2. Arquitectura y estructura del proyecto

La estructura principal del repositorio es la siguiente:

```text
elias-bracho-devops-6/
├── .github/
│   └── workflows/
│       └── ci-pipeline.yml
├── api/
│   ├── src/
│   │   ├── app.py
│   │   ├── requirements.txt
│   │   └── requirements-dev.txt
│   ├── tests/
│   │   └── test_app.py
│   └── Dockerfile
├── config/
├── frontend/
│   ├── src/
│   │   ├── index.html
│   │   └── nginx.conf
│   └── Dockerfile
├── .env.example
├── .gitignore
├── compose.yaml
└── README.md
```

## 3. Requisitos previos

Para ejecutar el proyecto se necesitan las siguientes herramientas:

- Windows, Linux o macOS.
- Docker Desktop o Docker Engine.
- Docker Compose.
- Git.
- Python 3.12 o superior para ejecutar las pruebas localmente.
- Visual Studio Code (opcional, recomendado para editar el proyecto).

## 4. Instalación y configuración

Primero, clonar el repositorio:

```bash
git clone https://github.com/MrElais/elias-bracho-devops-6.git
```

Ingresar a la carpeta del proyecto:

```bash
cd elias-bracho-devops-6
```

Verificar que Docker esté iniciado y validar la configuración de Docker Compose:

```bash
docker compose config
```

El archivo `.env.example` proporciona una referencia para las variables de configuración del proyecto. Si se requiere una configuración local, se puede copiar como base:

**PowerShell:**

```powershell
Copy-Item .env.example .env
```

Los valores locales deben ajustarse según las necesidades del entorno, evitando utilizar credenciales reales dentro de archivos versionados.

## 5. Ejecución de la solución

Para construir las imágenes e iniciar los servicios:

```bash
docker compose up -d --build
```

Este comando construye las imágenes del frontend y de la API e inicia los contenedores en segundo plano.

Para comprobar el estado de los servicios:

```bash
docker compose ps
```

Los contenedores deben aparecer activos y con sus respectivos healthchecks en estado saludable (`healthy`).

## 6. Acceso y verificación

Una vez iniciados los servicios, se puede acceder a la aplicación desde el navegador:

**Frontend:**

http://localhost:8080

La interfaz presenta un catálogo con tres documentos simulados:

- Manual de usuario.
- Guía de instalación.
- Política de seguridad.

**API mediante el frontend:**

http://localhost:8080/api/documentos

Este endpoint devuelve información en formato JSON con el total de documentos y sus respectivos datos.

**Endpoint de salud:**

http://localhost:8080/health

Permite comprobar el estado de la API a través del proxy configurado en Nginx.

La API utiliza el puerto interno 5000 y no necesita publicar directamente ese puerto en el equipo local, ya que las solicitudes se canalizan mediante el frontend.

## 7. Ejecución de pruebas automatizadas

El proyecto utiliza pytest para comprobar el funcionamiento de los endpoints de la API.

Para ejecutar las pruebas localmente, se recomienda crear un entorno virtual:

```powershell
python -m venv .venv
```

Activar el entorno virtual:

```powershell
.\.venv\Scripts\Activate.ps1
```

Instalar las dependencias de desarrollo:

```powershell
python -m pip install -r api/src/requirements-dev.txt
```

Ejecutar las pruebas:

```powershell
python -m pytest api/tests/ -v
```

Las pruebas verifican:

- Que el endpoint `/health` responda correctamente.
- Que el endpoint `/api/documentos` entregue el total esperado de documentos y sus respectivos registros.

El resultado satisfactorio esperado es de dos pruebas aprobadas (`2 passed`).

## 8. Integración continua con GitHub Actions

El repositorio incorpora un workflow ubicado en:

`.github/workflows/ci-pipeline.yml`

El pipeline se ejecuta automáticamente ante eventos `push` y `pull_request` dirigidos a la rama `main`.

Sus principales etapas son:

1. Obtener el código del repositorio.
2. Configurar el entorno Python.
3. Instalar las dependencias.
4. Ejecutar las pruebas automatizadas con pytest.
5. Validar la configuración de Docker Compose.
6. Construir las imágenes de los servicios.
7. Ejecutar una simulación de despliegue.

Esta automatización permite detectar errores durante la integración del código y comprobar que la solución mantiene su configuración y pruebas operativas.

## 9. Seguridad y protección de información sensible

Para reducir el riesgo de publicar credenciales o información sensible se aplicaron las siguientes medidas:

**Uso de `.env.example`:**

Se utiliza como archivo de referencia para documentar las variables de configuración necesarias, sin almacenar credenciales reales. Los valores incluidos deben ser ficticios o de ejemplo.

**Uso de `.gitignore`:**

Se excluyen archivos y directorios que no deben incorporarse al repositorio, incluyendo:

- `.env`, para evitar publicar configuraciones locales que puedan contener información sensible.
- `.venv/`, para evitar subir el entorno virtual de Python.
- `__pycache__/`, para excluir archivos temporales de Python.
- `.pytest_cache/`, para excluir archivos temporales generados por pytest.
- `*.pyc`, para excluir archivos compilados de Python.

**Buenas prácticas adicionales:**

- No escribir contraseñas, tokens ni claves directamente en el código fuente.
- No publicar archivos `.env` en GitHub.
- Revisar los archivos antes de ejecutar `git add` y realizar un commit.
- Mantener las imágenes y dependencias actualizadas.
- Aplicar permisos mínimos necesarios a los servicios y automatizaciones.

## 10. Detención del entorno

Para detener los servicios y eliminar los contenedores y la red creada por Docker Compose:

```bash
docker compose down
```

Para revisar posteriormente el estado de los servicios:

```bash
docker compose ps
```

Este procedimiento permite finalizar la ejecución local de manera ordenada sin eliminar las imágenes construidas.

## 11. Análisis de resultados

Durante el desarrollo se implementó y verificó una solución multicomponente que integra una interfaz web y una API mediante Docker Compose.

Las pruebas automatizadas permitieron comprobar el funcionamiento de los endpoints y detectar una inconsistencia introducida intencionalmente en una prueba. Después de corregirla, ambas pruebas finalizaron satisfactoriamente.

La integración continua mediante GitHub Actions permitió automatizar la instalación de dependencias, ejecución de pruebas, validación de Docker Compose, construcción de imágenes y simulación de despliegue.

Finalmente, el despliegue local permitió comprobar que ambos contenedores iniciaban correctamente, que sus healthchecks se encontraban saludables y que el frontend podía obtener información desde la API mediante la red interna de Docker Compose.

En conjunto, los resultados demuestran que la solución es reproducible, verificable y cuenta con una estructura que facilita su mantenimiento.

## 12. Mejoras futuras propuestas

Aunque la solución cumple con los objetivos del proyecto, se identifican oportunidades para fortalecerla:

**Automatización:**
- Incorporar análisis estático del código y comprobaciones de calidad.
- Automatizar pruebas adicionales de integración.
- Incorporar escaneo de vulnerabilidades de las imágenes Docker dentro de GitHub Actions.

**Configuración:**
- Centralizar las variables de entorno para facilitar la administración entre distintos ambientes.
- Definir versiones específicas de las imágenes utilizadas.
- Incorporar configuraciones diferenciadas para desarrollo y producción.

**Integración y despliegue:**
- Implementar un despliegue automatizado en un servidor o plataforma Cloud.
- Incorporar ambientes separados de pruebas y producción.
- Agregar monitoreo y alertas para detectar problemas en los servicios.

**Seguridad:**
- Utilizar secretos protegidos de GitHub Actions cuando se incorporen credenciales.
- Aplicar permisos mínimos a los workflows.
- Realizar análisis periódicos de dependencias e imágenes.
- Mantener actualizadas las imágenes base y las bibliotecas utilizadas.

Estas mejoras permitirían evolucionar la solución hacia un entorno más robusto, automatizado y preparado para escenarios de producción.

## 13. Conclusión

El proyecto permitió aplicar los principales conceptos de DevOps mediante el control de versiones con Git, la contenerización con Docker, la definición de infraestructura mediante Docker Compose y la integración continua con GitHub Actions.

La documentación de este repositorio reúne los procedimientos necesarios para instalar, configurar, ejecutar, probar y verificar la solución, además de establecer buenas prácticas para proteger la información sensible.

De esta manera, se entrega un portafolio técnico que permite comprender la arquitectura implementada, reproducir el entorno local y reconocer oportunidades de mejora para futuras implementaciones.