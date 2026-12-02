# Imagen base oficial y ligera de Python
FROM python:3.12-slim

# Establece el directorio de trabajo dentro del contenedor
WORKDIR /app

# Copia el archivo de Python al contenedor
COPY app.py .

# Comando que se ejecuta al iniciar el contenedor
CMD ["python", "app.py"]
