FROM python:3.11-slim

WORKDIR /app

# Устанавливаем зависимости
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Копируем код
COPY . .

# Создаем папку для данных
RUN mkdir -p /data

# Запускаем
CMD ["uvicorn", "app:app", "--host", "0.0.0.0", "--port", "8000"]