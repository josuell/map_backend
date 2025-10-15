FROM python:slim-bookworm

ARG UID
ARG GID

# Set environment variables
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

# Install system dependencies (incl. for WeasyPrint)
RUN apt-get update && \
    DEBIAN_FRONTEND=noninteractive apt-get install -y \
    nano sed curl git wget locales \
    gcc libpq-dev python3-dev python3-venv gdal-bin \
    libglib2.0-0 \
    libgirepository-1.0-1 \
    libcairo2 \
    libpango-1.0-0 \
    libpangocairo-1.0-0 \
    libgdk-pixbuf-2.0-0 \
    libffi8 \
    shared-mime-info \
    libglib2.0-dev \
    libgirepository1.0-dev \
    libcairo2-dev \
    libpango1.0-dev \
    libgdk-pixbuf2.0-dev \
    libffi-dev \
    gir1.2-pango-1.0 \
    cron \
    && apt-get clean && rm -rf /var/lib/apt/lists/*

# Set the locale
RUN sed -i '/fr_FR.UTF-8/s/^# //g' /etc/locale.gen && \
    locale-gen
ENV LANG=fr_FR.UTF-8  
ENV LANGUAGE=fr_FR:en  
ENV LC_ALL=fr_FR.UTF-8  

# Create and activate virtual environment
RUN python3 -m venv --system-site-packages /opt/venv
ENV PATH="/opt/venv/bin:$PATH"

# Set working directory
WORKDIR /code

# Copy project files
COPY . /code/

# Upgrade pip and install Python dependencies
RUN pip install --upgrade pip setuptools wheel
RUN pip install --no-cache-dir -r requirements.txt

# Optional: alias for convenience (won't affect Docker container itself)
RUN echo 'alias python=python3' >> ~/.bashrc

# Timezone (optional, requires TZ env var at runtime)
RUN ln -snf /usr/share/zoneinfo/${TZ:-Europe/Paris} /etc/localtime && \
    echo ${TZ:-Europe/Paris} > /etc/timezone && \
    dpkg-reconfigure -f noninteractive tzdata

# Final cleanup
RUN apt-get autoremove -y && \
    apt-get clean && \
    rm -rf /var/lib/apt/lists/* /tmp/* /var/tmp/*
