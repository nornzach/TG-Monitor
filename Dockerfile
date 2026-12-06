FROM debian:bookworm-slim

WORKDIR /app

# Install git (for opentele git dependency), prebuilt python3-pyqt5 (avoids source
# compilation on arm64), and gcc/python3-dev (for tgcrypto C extension).
RUN apt-get update && apt-get install -y --no-install-recommends \
    python3 \
    python3-dev \
    python3-pip \
    python3-venv \
    python3-pyqt5 \
    gcc \
    git \
    ca-certificates \
    && rm -rf /var/lib/apt/lists/*

RUN python3 -m venv --system-site-packages /opt/venv
ENV PATH="/opt/venv/bin:$PATH"

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .
RUN mkdir -p data/media

EXPOSE 8098
CMD ["python", "main.py"]
