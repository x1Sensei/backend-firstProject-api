# 1. Usamos una imagen de Python oficial (liviana)
FROM python:3.10-slim

# 2. Creamos una carpeta de trabajo dentro del contenedor
WORKDIR /app

# 3. Copiamos SOLO el archivo de requisitos primero (para aprovechar el caché)
COPY requirements.txt .

# 4. Instalamos las dependencias
RUN pip install --no-cache-dir -r requirements.txt

# 5. Copiamos todo el resto del código
COPY . .

# 6. Le decimos al mundo que nuestra app escucha en el puerto 5000
EXPOSE 5000

# 7. El comando para prender la app cuando arranque el contenedor
CMD ["python", "run.py"]