FROM python:3.11-slim

ENV PYTHONUNBUFFERED=1 \
    PIP_NO_CACHE_DIR=1 \
    LIBGL_ALWAYS_SOFTWARE=1 \
    EGL_PLATFORM=surfaceless \
    MESA_LOADER_DRIVER_OVERRIDE=llvmpipe

RUN apt-get update && apt-get install -y --no-install-recommends \
    ffmpeg libegl1 libegl-mesa0 libgl1 libgl1-mesa-dri libgles2 libgbm1 libglib2.0-0 libosmesa6 \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY app.py .
COPY cenas ./cenas

EXPOSE 10000
CMD ["gunicorn", "--bind", "0.0.0.0:10000", "--workers", "1", "--threads", "2", "--timeout", "240", "app:app"]
