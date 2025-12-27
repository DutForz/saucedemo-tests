FROM python:3.10-slim

WORKDIR /app

# Установка Chromium и ChromeDriver для Linux
RUN apt-get update && \
    apt-get install -y \
    wget \
    ca-certificates \
    fonts-liberation \
    libappindicator3-1 \
    libasound2 \
    libatk-bridge2.0-0 \
    libcairo2 \
    libcups2 \
    libdbus-1-3 \
    libdrm2 \
    libgbm1 \
    libgdk-pixbuf-2.0-0 \
    libglib2.0-0 \
    libgtk-3-0 \
    libnspr4 \
    libnss3 \
    libpango-1.0-0 \
    libx11-6 \
    libxcomposite1 \
    libxdamage1 \
    libxext6 \
    libxfixes3 \
    libxrandr2 \
    libgbm-dev \
    chromium-driver \
    chromium && \
    rm -rf /var/lib/apt/lists/*

# Создаем символические ссылки для совместимости
RUN ln -sf /usr/bin/chromium /usr/bin/google-chrome || true

# Установка Python зависимостей
COPY requirements.txt .
RUN pip install -r requirements.txt --no-cache-dir

# Копирование проекта
COPY . .

# Создание директорий
RUN mkdir -p allure-results screenshots && \
    chmod -R 755 .

# Настройка путей
ENV PYTHONPATH=/app
ENV PATH="/usr/bin:${PATH}"

# Проверка установки Chromium и ChromeDriver
RUN chromium --version && \
    chromedriver --version

CMD ["pytest", "-v", "--alluredir=allure-results"]