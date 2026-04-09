# caso02 — Flask Excel API

API REST construida con **Flask** que genera un archivo Excel estilizado (`votantes.xlsx`) a partir de datos leídos desde `datos.json`. Los datos pueden también enviarse dinámicamente vía `POST`.

---

## Requisitos previos

| Herramienta | Versión mínima |
|-------------|---------------|
| Docker      | 20.10+        |
| Python      | 3.11+ (solo para ejecución local) |

---

## Estructura del proyecto

```
caso02/
├── app.py                  # Aplicación Flask principal
├── datos.json              # Datos de votantes (fuente de datos)
├── requirements.txt        # Dependencias Python
├── Dockerfile              # Imagen básica
├── Dockerfile.optimizado   # Imagen slim + usuario sin privilegios
├── Dockerfile.multistage   # Build multi-etapa (builder + runner)
└── README.md
```

---

## Ejecución local (sin Docker)

```bash
# 1. Crear entorno virtual
python -m venv venv

# 2. Activar entorno virtual
# Windows
venv\Scripts\activate
# Linux / macOS
source venv/bin/activate

# 3. Instalar dependencias
pip install -r requirements.txt

# 4. Ejecutar la aplicación
python app.py
```

La API estará disponible en `http://localhost:5000`.

---

## Ejecución con Docker

### Opción 1 — Dockerfile básico

Imagen completa de Python 3.11. Más sencilla, mayor tamaño (~1 GB).

```bash
# Construir la imagen
docker build -t caso02:basico -f Dockerfile .

# Ejecutar el contenedor
docker run -p 5000:5000 --name caso02_basico caso02:basico
```

---

### Opción 2 — Dockerfile optimizado

Imagen **slim** (~150 MB), sin caché de pip y con usuario sin privilegios.

```bash
# Construir la imagen
docker build -t caso02:optimizado -f Dockerfile.optimizado .

# Ejecutar el contenedor
docker run -p 5000:5000 --name caso02_opt caso02:optimizado
```

**Ventajas sobre el básico:**
- Imagen final hasta 6× más pequeña
- Sin caché de pip dentro de la imagen
- Corre como usuario sin privilegios (seguridad)
- Aprovecha caché de capas de Docker durante el build

---

### Opción 3 — Dockerfile multi-stage

Build en **dos etapas**: la primera instala las dependencias; la segunda copia solo lo necesario. La herramienta de build nunca entra en la imagen final.

```bash
# Construir la imagen
docker build -t caso02:multistage -f Dockerfile.multistage .

# Ejecutar el contenedor
docker run -p 5000:5000 --name caso02_ms caso02:multistage
```

**Ventajas sobre el optimizado:**
- Las herramientas de compilación (`gcc`, headers, etc.) no quedan en la imagen final
- El entorno virtual se construye de forma aislada y se transfiere limpio
- Mayor superficie de seguridad reducida

---

## Endpoints

### `GET /` — Genera Excel desde `datos.json`

```bash
curl http://localhost:5000/
```

Respuesta esperada:

```json
{
  "archivo": "/app/votantes.xlsx",
  "mensaje": "Archivo Excel generado correctamente",
  "total": 4
}
```

---

### `POST /` — Genera Excel con datos personalizados

Envía una lista JSON con los votantes que desees procesar:

```bash
curl -X POST http://localhost:5000/ \
  -H "Content-Type: application/json" \
  -d '[
    {
      "dni": 12345678,
      "nombre": "JUAN PEREZ GARCIA",
      "miembro_mesa": false,
      "ubicacion": "LIMA / LIMA / MIRAFLORES",
      "local": "IE SAN MARTIN",
      "direccion": "AV LARCO 100"
    }
  ]'
```

Respuesta esperada:

```json
{
  "archivo": "/app/votantes.xlsx",
  "mensaje": "Archivo Excel generado correctamente",
  "total": 1
}
```

---

## Modificar los datos predeterminados

Edita `datos.json` con cualquier editor de texto o herramienta y reinicia el servidor. El formato debe ser una lista de objetos con los campos:
`dni`, `nombre`, `miembro_mesa`, `ubicacion`, `local`, `direccion`.

---

## Comparativa de imágenes

| Dockerfile         | Imagen base       | Tamaño aprox. | Usuario sin privilegios | Multi-stage |
|--------------------|-------------------|---------------|------------------------|-------------|
| `Dockerfile`       | python:3.11       | ~1.0 GB       | No                     | No          |
| `Dockerfile.optimizado` | python:3.11-slim | ~180 MB  | Sí                     | No          |
| `Dockerfile.multistage` | python:3.11-slim | ~170 MB  | Sí                     | Sí          |

---

## Comandos útiles de Docker

```bash
# Ver imágenes construidas
docker images | grep caso02

# Ver contenedores en ejecución
docker ps

# Detener y eliminar un contenedor
docker stop caso02_basico && docker rm caso02_basico

# Eliminar todas las imágenes del proyecto
docker rmi caso02:basico caso02:optimizado caso02:multistage
```

---

## Dependencias

| Paquete    | Versión   | Uso                              |
|------------|-----------|----------------------------------|
| Flask      | 3.0.0     | Framework web / API REST         |
| pandas     | latest    | Creación del DataFrame y Excel   |
| openpyxl   | latest    | Estilos y formato del Excel      |
