# Multi-stage build para optimizar tama??o de imagen
FROM python:3.11-slim as builder

# Instalar dependencias de sistema
RUN apt-get update && apt-get install -y \
    gcc \
    g++ \
    && rm -rf /var/lib/apt/lists/*

# Crear directorio de trabajo
WORKDIR /app

# Copiar requirements y instalar de pendencias
COPY requirements.txt .
RUN pip install --no-cache-dir --user -r requirements.txt

# Descargar modelo de embeddings (pre-cache) - UPDATED TO E5
RUN python -c "from sentence_transformers import SentenceTransformer; SentenceTransformer('intfloat/multilingual-e5-small')"

# Imagen final
FROM python:3.11-slim

# Copiar dependencias instaladas
COPY --from=builder /root/.local /root/.local
COPY --from=builder /root/.cache /root/.cache

# Asegurar que los scripts en .local est??n en PATH
ENV PATH=/root/.local/bin:$PATH

# Crear directorio de trabajo
WORKDIR /app

# Copiar c??digo de la aplicaci??n
COPY . .

# Crear directorio de configuraci??n de Streamlit
RUN mkdir -p /root/.streamlit

# Copiar configuraci??n de Streamlit
COPY .streamlit/config.toml /root/.streamlit/config.toml

# Variables de entorno
ENV GROQ_API_KEY=${GROQ_API_KEY}
ENV STREAMLIT_SERVER_PORT=8501
ENV STREAMLIT_SERVER_ADDRESS=0.0.0.0
ENV STREAMLIT_SERVER_HEADLESS=true
ENV STREAMLIT_BROWSER_GATHER_USAGE_STATS=false

# Exponer puerto de Streamlit
EXPOSE 8501

# Health check
HEALTHCHECK --interval=30s --timeout=10s --start-period=40s --retries=3 \
  CMD python -c "import urllib.request; urllib.request.urlopen('http://localhost:8501/_stcore/health')" || exit 1

# Comando por defecto
CMD ["/root/.local/bin/streamlit", "run", "app_web.py", "--server.port=8501", "--server.address=0.0.0.0"]
