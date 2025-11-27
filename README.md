# Flight API - Django REST API

REST API для управления авиарейсами, реализующий CRUD операции и List.

## Модель данных

**Авиарейс (Flight)**
- `flight_number` (string) – Номер рейса
- `departure_city` (string) – Город вылета
- `arrival_city` (string) – Город прилета
- `departure_time` (datetime) – Время вылета
- `status` (string) – Статус ("По расписанию", "Задержан")

## Установка и запуск

1. Создайте виртуальное окружение:
```bash
python3 -m venv venv
source venv/bin/activate  # Linux/Mac
# или
venv\Scripts\activate  # Windows
```

2. Установите зависимости:
```bash
pip install -r requirements.txt
```

3. Примените миграции:
```bash
python manage.py migrate
```

4. Запустите сервер:
```bash
python manage.py runserver
```

Сервер будет доступен по адресу: http://localhost:8000

## API Endpoints

### Список всех рейсов (List)
```
GET /api/flights/
```

### Получить рейс по ID (Read)
```
GET /api/flights/{id}/
```

### Создать новый рейс (Create)
```
POST /api/flights/
Content-Type: application/json

{
    "flight_number": "SU123",
    "departure_city": "Москва",
    "arrival_city": "Санкт-Петербург",
    "departure_time": "2024-12-20T10:00:00Z",
    "status": "По расписанию"
}
```

### Обновить рейс (Update)
```
PUT /api/flights/{id}/
Content-Type: application/json

{
    "flight_number": "SU123",
    "departure_city": "Москва",
    "arrival_city": "Санкт-Петербург",
    "departure_time": "2024-12-20T11:00:00Z",
    "status": "Задержан"
}
```

### Удалить рейс (Delete)
```
DELETE /api/flights/{id}/
```

## Примеры использования с curl

### Создать рейс
```bash
curl -X POST http://localhost:8000/api/flights/ \
  -H "Content-Type: application/json" \
  -d '{
    "flight_number": "SU123",
    "departure_city": "Москва",
    "arrival_city": "Санкт-Петербург",
    "departure_time": "2024-12-20T10:00:00Z",
    "status": "По расписанию"
  }'
```

### Получить список рейсов
```bash
curl http://localhost:8000/api/flights/
```

### Получить рейс по ID
```bash
curl http://localhost:8000/api/flights/1/
```

### Обновить рейс
```bash
curl -X PUT http://localhost:8000/api/flights/1/ \
  -H "Content-Type: application/json" \
  -d '{
    "flight_number": "SU123",
    "departure_city": "Москва",
    "arrival_city": "Санкт-Петербург",
    "departure_time": "2024-12-20T11:00:00Z",
    "status": "Задержан"
  }'
```

### Удалить рейс
```bash
curl -X DELETE http://localhost:8000/api/flights/1/
```

## Технологии

- Django 5.2.8
- Django REST Framework 3.16.1
- SQLite (база данных по умолчанию)

