# Imagen base de Python
FROM python:3.12-slim

# Directorio de trabajo
WORKDIR /app

# Instalar dependencias
COPY src/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copiar código de la aplicación
COPY src/ .

# Puerto interno de Flask
EXPOSE 5000

# Ejecutar la API con Gunicorn
CMD ["gunicorn", "--bind", "0.0.0.0:5000", "app:app"]
