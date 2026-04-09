# Dockerfile básico
# Imagen base oficial de Python 3.11
FROM python:3.11

# Directorio de trabajo dentro del contenedor
WORKDIR /app

# Copiar dependencias e instalarlas
COPY requirements.txt .
RUN pip install -r requirements.txt

# Copiar el código fuente y los datos
COPY app.py datos.json ./

# Exponer el puerto de Flask
EXPOSE 5000

# Comando de inicio
CMD ["python", "app.py"]
