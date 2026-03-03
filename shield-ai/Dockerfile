# Dockerfile para la aplicación Flask con IA de generación de tokens y detección de anomalías
FROM python:3.9

# Instalar Flask y Scikit-learn para IA
RUN pip install flask scikit-learn

# Copiar los archivos necesarios al contenedor
COPY app.py /opt/app.py
COPY logs.txt /opt/logs.txt
COPY flag.txt /opt/flag.txt

# Exponer el puerto
EXPOSE 80

# Comando para ejecutar la aplicación Flask
CMD ["python3", "/opt/app.py"]
