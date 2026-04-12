# YClients API Python Client - Быстрый старт

## Что это?

Универсальный асинхронный Python клиент для работы с API YClients. Создан для использования во всех ваших проектах через git submodule.

## Структура проекта

```
yclients-api-python/
├── yclients_api.py      # Основной класс API
├── __init__.py          # Инициализация пакета
├── requirements.txt     # Зависимости (aiohttp)
├── example.py           # Примеры использования
├── README.md            # Полная документация
├── INTEGRATION.md       # Инструкция по интеграции
└── CHANGELOG.md         # История изменений
```

## Быстрая интеграция в существующий проект

### Шаг 1: Добавьте submodule

```bash
cd C:\github\your-project
git submodule add C:\github\yclients-api-python yclients_api_python
```

### Шаг 2: Используйте в коде

```python
from yclients_api_python import YClientsAPI

api = YClientsAPI(
    token="your_token",
    company_id=123456,
    login="your_login",
    password="your_password",
    chain_id=789  # опционально
)

await api.auth()
clients = await api.client_search(search_filter)
```

### Шаг 3: Обновление

```bash
git submodule update --remote yclients_api_python
```

## Основные методы

- **Клиенты**: `client_search()`, `get_client()`, `create_client()`, `update_client()`
- **Записи**: `get_records_list()`, `get_record()`
- **Услуги**: `get_services()`, `get_service_categories()`
- **Лояльность**: `get_loyalty_card_types()`, `issue_loyalty_card_to_client()`
- **Финансы**: `get_finance_transactions()`, `get_sale_document()`
- **SMS**: `run_sms_mailing()`

## Документация

- `README.md` - полная документация API
- `INTEGRATION.md` - подробная инструкция по интеграции
- `example.py` - рабочие примеры кода

## Версия

Текущая версия: **1.0.0**

## Следующие шаги

1. Прочитайте `INTEGRATION.md` для выбора способа интеграции
2. Изучите `example.py` для понимания работы с API
3. Добавьте submodule в ваши проекты
4. Замените старые импорты на новые
