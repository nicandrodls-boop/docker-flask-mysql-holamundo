# 1️⃣ Imagen base de Python
FROM python:3.10

# 2️⃣ Establecer directorio de trabajo dentro del contenedor
WORKDIR /app

# 3️⃣ Copiar todos los archivos del proyecto al contenedor
COPY . /app

# 4️⃣ Instalar dependencias necesarias
RUN pip install flask mysql-connector-python

# 5️⃣ Exponer el puerto 5000 (el mismo que usa Flask)
EXPOSE 5000

# 6️⃣ Comando para ejecutar la aplicación
CMD ["python", "app.py"]
