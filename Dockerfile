FROM python:3.11-slim

# Устанавливаем системные зависимости и Rust (на случай если компиляция всё же понадобится)
RUN apt-get update && apt-get install -y --no-install-recommends \
    gcc \
    libffi-dev \
    curl \
    && rm -rf /var/lib/apt/lists/*

# Устанавливаем Rust
RUN curl --proto '=https' --tlsv1.2 -sSf https://sh.rustup.rs | sh -s -- -y
ENV PATH="/root/.cargo/bin:${PATH}"

WORKDIR /app

# Сначала копируем только requirements.txt, чтобы использовать кеш Docker
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Копируем остальной код
COPY . .

# Указываем команду для запуска бота (замените main.py на ваш файл)
CMD ["python", "main.py"]
