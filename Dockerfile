FROM python:3.12-slim

# Браузер Chromium і драйвер для headless-запуску Selenium-тестів
RUN apt-get update && apt-get install -y --no-install-recommends \
        chromium chromium-driver \
    && rm -rf /var/lib/apt/lists/*

ENV CHROME_BIN=/usr/bin/chromium \
    CHROMEDRIVER_PATH=/usr/bin/chromedriver \
    HEADLESS=1 \
    PYTHONDONTWRITEBYTECODE=1

WORKDIR /app

# Спочатку залежності (кешується окремим шаром)
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

# Результати Allure потрапляють у reports/allure-results
CMD ["pytest"]
