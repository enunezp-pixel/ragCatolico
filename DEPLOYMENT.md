# 🚀 Guía de Deployment - Streamlit con Docker

> **Actualizado:** Sistema configurado para Streamlit con Docker y acceso público

## 📋 Tabla de Contenidos

1. [Prerequisitos](#prerequisitos)
2. [Instalación Rápida](#instalación-rápida)
3. [Configuración](#configuración)
4. [Deployment Local](#deployment-local)
5. [Deployment en Servidor (Acceso Público)](#deployment-en-servidor-acceso-público)
6. [Monitoreo y Mantenimiento](#monitoreo-y-mantenimiento)
7. [Troubleshooting](#troubleshooting)

---

## 📦 Prerequisitos

### Software Requerido

- **Docker** >= 20.10
- **Docker Compose** >= 2.0
- **Git**
- Mínimo **4GB RAM** disponible
- **5GB de espacio en disco** (para embeddings y modelos)

### Instalación de Docker

#### Linux (Ubuntu/Debian):
```bash
# Instalar Docker
curl -fsSL https://get.docker.com -o get-docker.sh
sudo sh get-docker.sh

# Instalar Docker Compose
sudo apt-get update
sudo apt-get install docker-compose-plugin

# Agregar usuario al grupo docker
sudo usermod -aG docker $USER
newgrp docker
```

#### macOS:
```bash
# Instalar Docker Desktop desde:
# https://www.docker.com/products/docker-desktop
```

#### Windows:
```bash
# Instalar Docker Desktop desde:
# https://www.docker.com/products/docker-desktop
# Asegurar que WSL2 esté habilitado
```

---

## ⚡ Instalación Rápida

### 1. Clonar el repositorio

```bash
cd /opt
sudo git clone https://github.com/enunezp-pixel/ragCatolico.git
cd ragCatolico
```

### 2. Configurar variables de entorno

```bash
# Copiar archivo de ejemplo
cp .env.example .env

# Editar y agregar tu API key de Groq
nano .env  # o vim .env, o cualquier editor
```

**Contenido de `.env`:**
```env
# API Key de Groq (REQUERIDO)
GROQ_API_KEY=gsk_tu_api_key_aqui

# Configuración opcional
STREAMLIT_SERVER_PORT=8501
```

### 3. Generar embeddings (si no los tienes)

```bash
# Si no tienes el directorio rag_biblia/embeddings, genera los embeddings:
python3 generar_embeddings.py
```

### 4. Iniciar la aplicación

```bash
# Opción 1: Usar el script automatizado
./start.sh

# Opción 2: Usar docker-compose directamente
docker-compose up -d --build
```

### 5. Acceder a la aplicación

Abre tu navegador en: **http://localhost:8501**

---

## ⚙️ Configuración

### Estructura de Archivos

```
ragCatolico/
├── Dockerfile                      # Imagen Docker para Streamlit
├── docker-compose.yml              # Orquestación de servicios
├── start.sh                        # Script de inicio automatizado
├── nginx.conf                      # Configuración de Nginx (opcional)
├── .env                           # Variables de entorno (NO versionar)
├── .env.example                   # Ejemplo de variables de entorno
├── .streamlit/
│   ├── config.toml                # Configuración de Streamlit
│   └── secrets.toml.example       # Ejemplo de secrets
├── rag_biblia/
│   └── embeddings/                # Embeddings pre-generados
├── app_web.py                     # Aplicación Streamlit principal
├── system_prompts.py              # Sistema de prompts
└── requirements.txt               # Dependencias Python
```

### Variables de Entorno

| Variable | Requerida | Default | Descripción |
|----------|-----------|---------|-------------|
| `GROQ_API_KEY` | ✅ | - | API key de Groq |
| `STREAMLIT_SERVER_PORT` | ❌ | 8501 | Puerto de Streamlit |
| `STREAMLIT_SERVER_ADDRESS` | ❌ | 0.0.0.0 | Dirección de escucha |
| `STREAMLIT_SERVER_HEADLESS` | ❌ | true | Modo sin UI |

### Configuración de Streamlit

Edita `.streamlit/config.toml` para personalizar:

```toml
[theme]
primaryColor = "#1f77b4"        # Color principal
backgroundColor = "#ffffff"      # Color de fondo
secondaryBackgroundColor = "#f0f2f6"
textColor = "#262730"
font = "sans serif"

[server]
maxUploadSize = 200             # Tamaño máximo de carga (MB)
```

---

## 🏠 Deployment Local

### Sin Nginx (Más Simple)

```bash
# Iniciar solo Streamlit
docker-compose up -d --build

# Acceder en: http://localhost:8501
```

### Con Nginx (Recomendado para Producción)

```bash
# Iniciar con Nginx como reverse proxy
docker-compose --profile with-nginx up -d --build

# Acceder en: http://localhost
```

### Comandos Útiles

```bash
# Ver logs en tiempo real
docker-compose logs -f streamlit-app

# Detener servicios
docker-compose down

# Reiniciar servicios
docker-compose restart

# Reconstruir imagen
docker-compose up -d --build --force-recreate

# Ver estado de contenedores
docker-compose ps
```

---

## 🌍 Deployment en Servidor (Acceso Público)

### Opción 1: VPS (DigitalOcean, Linode, AWS EC2, etc.)

#### 1. Conectar al servidor

```bash
ssh user@tu-servidor.com
```

#### 2. Instalar Docker (si no está instalado)

```bash
curl -fsSL https://get.docker.com -o get-docker.sh
sudo sh get-docker.sh
sudo usermod -aG docker $USER
```

#### 3. Clonar repositorio y configurar

```bash
git clone https://github.com/enunezp-pixel/ragCatolico.git
cd ragCatolico

# Configurar .env
cp .env.example .env
nano .env  # Agregar GROQ_API_KEY
```

#### 4. Configurar Firewall

```bash
# Ubuntu/Debian con UFW
sudo ufw allow 22     # SSH
sudo ufw allow 80     # HTTP
sudo ufw allow 443    # HTTPS (si usas SSL)
sudo ufw enable

# O abrir puertos en el panel de control de tu VPS
```

#### 5. Iniciar aplicación

```bash
./start.sh
# O directamente:
docker-compose --profile with-nginx up -d --build
```

#### 6. Configurar dominio (opcional)

**a) Apuntar tu dominio al servidor:**
- Crear registro A en tu DNS apuntando a la IP del servidor
- Esperar propagación DNS (5-30 minutos)

**b) Configurar Nginx con tu dominio:**

Edita `nginx.conf`:
```nginx
server {
    listen 80;
    server_name tu-dominio.com;  # Cambiar aquí
    # ... resto de la configuración
}
```

**c) Agregar SSL con Let's Encrypt (opcional):**

```bash
# Instalar Certbot
sudo apt-get install certbot python3-certbot-nginx

# Obtener certificado SSL
sudo certbot --nginx -d tu-dominio.com

# Renovación automática ya está configurada
```

### Opción 2: Streamlit Cloud (Más Fácil, Gratis)

1. Fork del repositorio en GitHub
2. Ve a https://share.streamlit.io
3. Conecta tu cuenta de GitHub
4. Selecciona el repositorio y branch
5. Configura secrets en Settings > Secrets:
   ```toml
   GROQ_API_KEY = "tu_api_key_aqui"
   ```
6. Deploy automático

**Ventajas:**
- ✅ Gratis para proyectos públicos
- ✅ HTTPS automático
- ✅ URL pública automática
- ✅ No necesitas servidor

**Desventajas:**
- ❌ Recursos limitados
- ❌ App se duerme si no se usa
- ❌ Requiere repositorio público (o plan de pago)

### Opción 3: Cloud Providers

#### AWS (Elastic Beanstalk o ECS)
#### Google Cloud (Cloud Run)
#### Azure (Container Instances)

*(Documentación detallada disponible en solicitud)*

---

## 📊 Monitoreo y Mantenimiento

### Ver Logs

```bash
# Logs de Streamlit
docker-compose logs -f streamlit-app

# Logs de Nginx (si está activo)
docker-compose logs -f nginx

# Logs de todos los servicios
docker-compose logs -f
```

### Monitorear Recursos

```bash
# Ver uso de recursos de contenedores
docker stats

# Ver espacio en disco
docker system df
```

### Health Check

```bash
# Verificar estado del servicio
curl http://localhost:8501/_stcore/health

# Con Nginx
curl http://localhost/_stcore/health
```

### Actualizar Aplicación

```bash
# En el servidor
cd rag-Biblia
git pull origin main

# Reconstruir y reiniciar
docker-compose down
docker-compose up -d --build
```

### Backups

```bash
# Backup de embeddings
tar -czf embeddings_backup_$(date +%Y%m%d).tar.gz rag_biblia/embeddings/

# Backup de configuración
tar -czf config_backup_$(date +%Y%m%d).tar.gz .env .streamlit/
```

### Limpieza

```bash
# Eliminar imágenes no utilizadas
docker image prune -a

# Eliminar contenedores detenidos
docker container prune

# Limpieza completa del sistema
docker system prune -a --volumes
```

---

## 🔧 Troubleshooting

### Problema: "GROQ_API_KEY no configurada"

**Solución:**
```bash
# Verificar que .env existe y tiene la key
cat .env | grep GROQ_API_KEY

# Si no existe, crear .env
cp .env.example .env
nano .env  # Agregar la API key
```

### Problema: "No se encontró directorio de embeddings"

**Solución:**
```bash
# Generar embeddings
python3 generar_embeddings.py

# O copiar embeddings pre-generados
# scp -r embeddings/ user@servidor:/opt/ragCatolico/rag_biblia/
```

### Problema: Puerto 8501 ya en uso

**Solución:**
```bash
# Ver qué proceso usa el puerto
sudo lsof -i :8501

# Matar el proceso
kill -9 <PID>

# O cambiar el puerto en .env
echo "STREAMLIT_SERVER_PORT=8502" >> .env
```

### Problema: Contenedor no inicia

**Solución:**
```bash
# Ver logs detallados
docker-compose logs streamlit-app

# Verificar recursos disponibles
docker system df
free -h

# Reconstruir desde cero
docker-compose down -v
docker-compose up -d --build
```

### Problema: "Error de conexión con Groq"

**Solución:**
```bash
# Verificar API key
echo $GROQ_API_KEY

# Probar API key manualmente
curl -H "Authorization: Bearer $GROQ_API_KEY" \
  https://api.groq.com/openai/v1/models

# Verificar límites de rate
# https://console.groq.com/settings/billing
```

### Problema: Aplicación muy lenta

**Posibles causas y soluciones:**

1. **Embeddings muy grandes:**
   ```bash
   # Reducir top_k en la aplicación
   # Optimizar embeddings
   ```

2. **Poco RAM:**
   ```bash
   # Aumentar RAM del servidor
   # O reducir workers en docker-compose.yml
   ```

3. **Rate limit de Groq:**
   ```bash
   # Implementar caché
   # Reducir tamaño de contexto
   ```

### Problema: No puedo acceder desde internet

**Solución:**

1. **Verificar firewall:**
   ```bash
   sudo ufw status
   sudo ufw allow 80
   sudo ufw allow 443
   ```

2. **Verificar que la app escucha en 0.0.0.0:**
   ```bash
   docker exec rag-catolico-streamlit netstat -tuln | grep 8501
   ```

3. **Verificar reglas de seguridad en el proveedor cloud:**
   - AWS: Security Groups
   - GCP: Firewall Rules
   - Azure: Network Security Groups

---

## 📝 Comandos de Referencia Rápida

```bash
# Iniciar
./start.sh
# o
docker-compose up -d --build

# Ver logs
docker-compose logs -f streamlit-app

# Detener
docker-compose down

# Reiniciar
docker-compose restart

# Actualizar
git pull && docker-compose up -d --build

# Ver estado
docker-compose ps

# Acceder al contenedor
docker exec -it rag-catolico-streamlit bash

# Ver recursos
docker stats

# Limpieza
docker system prune -a
```

---

## 🔗 Enlaces Útiles

- **Repositorio:** https://github.com/enunezp-pixel/ragCatolico
- **Documentación Streamlit:** https://docs.streamlit.io
- **Docker Documentation:** https://docs.docker.com
- **Groq API:** https://console.groq.com

---

## 📞 Soporte

Si encuentras problemas:

1. Revisa esta guía de troubleshooting
2. Verifica los logs: `docker-compose logs -f`
3. Revisa issues en GitHub
4. Crea un nuevo issue con:
   - Descripción del problema
   - Logs relevantes
   - Configuración (sin exponer API keys)

---

**¡Listo para deployment! 🚀**
