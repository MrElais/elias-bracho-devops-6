# Imagen ligera de Nginx
FROM nginx:alpine

# Copiar la interfaz web
COPY src/ /usr/share/nginx/html/

# Copiar configuración del servidor
COPY src/nginx.conf /etc/nginx/conf.d/default.conf

# Puerto web del contenedor
EXPOSE 80
