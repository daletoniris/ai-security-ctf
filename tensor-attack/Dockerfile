# Usa una imagen de Python ligera
FROM python:3.9-slim

# Instala dependencias para scikit-learn, OpenCV y otras librerías necesarias
RUN apt-get update && apt-get install -y \
    python3-pip \
    libsm6 libxext6 libxrender-dev \
    && pip3 install --no-cache-dir scikit-learn opencv-python-headless flask

# Configura el directorio de trabajo
WORKDIR /app

# Copia los archivos necesarios
COPY app.py app.py
COPY model.py model.py

# Exponer el puerto para Flask
EXPOSE 5000

# Comando para ejecutar la aplicación
CMD ["python", "app.py"]
