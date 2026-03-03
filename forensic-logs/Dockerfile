# Dockerfile para la aplicación Flask que expone el archivo escondido
FROM python:3.9

# Instalar Flask
RUN pip install flask

# Copiar los archivos necesarios
COPY logs.txt /opt/logs.txt
COPY 212121rerere9898hghghdsdsds /opt/212121rerere9898hghghdsdsds
COPY path_traversal.txt /opt/path_traversal.txt
COPY app.py /opt/app.py

# Exponer el puerto
EXPOSE 80

# Comando para ejecutar la aplicación Flask
CMD ["python3", "/opt/app.py"]
