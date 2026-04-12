# YClients API Python Client

Асинхронный Python клиент для работы с API YClients.

## Установка

Добавьте этот репозиторий как git submodule в ваш проект:

```bash
git submodule add https://github.com/your-username/yclients-api-python.git
```

Или клонируйте напрямую:

```bash
git clone https://github.com/your-username/yclients-api-python.git
```

## Зависимости

```bash
pip install aiohttp
```

## Использование

### Базовая инициализация

```python
import asyncio
from yclients_api import YClientsAPI

async def main():
    # Инициализация клиента
    api = YClientsAPI(
        token="your_bearer_token",
        company_id=123456,
        login="your_login",
        password="your_password",
        chain_id=789  # опционально, для работы с депозитами и картами лояльности
    )
    
    # Авторизация (обязательно перед работой с клиентами)
    await api.auth()
    
    # Теперь можно использовать API
    client = await api.get_client(client_id=12345)
    print(client)

asyncio.run(main())
```

### Поиск клиентов

```python
search_filter = {
    "page": 0,
    "page_size": 200,
    "fields": ["id", "name", "surname", "phone", "email"],
    "order_by": "id",
    "order_by_direction": "desc",
    "operation": "AND",
    "filters": [
        {
            "type": "quick_search",
            "state": {
                "value": "Иван"
            }
        }
    ]
}

response = await api.client_search(search_filter)
clients = response["data"]
```

### Работа с записями

```python
# Получить записи за период
filter_object = {
    'start_date': '01.01.2026',
    'end_date': '31.01.2026',
}

records = await api.get_records_list(filter_object)
```

### Работа с картами лояльности

```python
# Получить типы карт
card_types = await api.get_loyalty_card_types()

# Получить карты клиента
cards = await api.get_client_loyalty_cards_by_id(client_id=12345)

# Выдать карту клиенту
card_data = {
    'loyalty_card_type_id': 60263,
    'client_phone': 79191111111,
}
result = await api.issue_loyalty_card_to_client(card_data)

# Добавить бонусы на карту
transaction_data = {
    'amount': 500,
    'title': 'Бонус за заполнение анкеты',
}
await api.add_transaction_to_loyalty_card(card_id=123, transaction_data=transaction_data)
```

### SMS рассылка

```python
await api.run_sms_mailing(
    sms_text="Здравствуйте! Напоминаем о вашей записи.",
    client_ids=[12345, 67890]
)
```

### Работа с услугами

```python
# Получить все услуги
services = await api.get_services()

# Получить категории услуг
categories = await api.get_service_categories()

# Получить конкретную услугу
service = await api.get_service(service_id=123)
```

### Финансовые транзакции

```python
filter_object = {
    'start_date': '01.01.2026',
    'end_date': '31.01.2026',
}

transactions = await api.get_finance_transactions(filter_object)
```

## Доступные методы

### Клиенты
- `client_search(search_object)` - поиск клиентов
- `get_client(client_id)` - получить клиента по ID
- `update_client(client_id, client_data)` - обновить данные клиента
- `create_client(client_data)` - создать нового клиента
- `get_clients_categories()` - получить категории клиентов

### Карты лояльности
- `get_loyalty_card_types()` - получить типы карт
- `get_client_loyalty_cards(client_phone)` - получить карты по телефону
- `get_client_loyalty_cards_by_id(client_id)` - получить карты по ID клиента
- `issue_loyalty_card_to_client(card_data)` - выдать карту
- `add_transaction_to_loyalty_card(card_id, transaction_data)` - добавить транзакцию

### Записи
- `get_records_list(filter_object)` - получить список записей (с автопагинацией)
- `get_record(record_id)` - получить запись по ID

### Финансы
- `get_finance_transactions(filter_object)` - получить транзакции (с автопагинацией)
- `get_finance_transaction(transaction_id)` - получить транзакцию по ID
- `get_sale_document(document_id)` - получить документ продажи

### Услуги
- `get_services()` - получить все услуги
- `get_service(service_id)` - получить услугу по ID
- `get_service_categories()` - получить категории услуг

### Пользователи и сотрудники
- `get_company_users()` - получить пользователей компании
- `get_staff_list()` - получить список сотрудников

### Депозиты
- `get_client_deposits(client_id)` - получить депозиты клиента
- `get_client_deposits_by_phone(client_phone)` - получить депозиты по телефону
- `get_deposit_history(deposit_id)` - получить историю депозита

### SMS
- `run_sms_mailing(sms_text, client_ids)` - отправить SMS рассылку

## Использование в других проектах

### Вариант 1: Git Submodule (рекомендуется)

```bash
# В корне вашего проекта
git submodule add https://github.com/your-username/yclients-api-python.git

# Импорт в коде
from yclients_api_python import YClientsAPI
```

### Вариант 2: Прямой импорт

Скопируйте файл `yclients_api.py` в ваш проект и импортируйте:

```python
from yclients_api import YClientsAPI
```

## Документация API

Полная документация YClients API: https://developers.yclients.com/

## Лицензия

MIT
