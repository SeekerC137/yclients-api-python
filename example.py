"""
Пример использования YClients API Client
"""
import asyncio
from yclients_api import YClientsAPI


async def main():
    # Инициализация клиента
    api = YClientsAPI(
        token="your_bearer_token",
        company_id=123456,
        login="your_login",
        password="your_password",
        chain_id=789  # опционально
    )

    # Авторизация
    await api.auth()

    # Пример 1: Поиск клиентов
    print("=== Поиск клиентов ===")
    search_filter = {
        "page": 0,
        "page_size": 10,
        "fields": ["id", "name", "surname", "phone", "email"],
        "order_by": "id",
        "order_by_direction": "desc",
        "operation": "AND",
        "filters": [
            {
                "operation": "OR",
                "filters": [
                    {
                        "operation": "AND",
                        "filters": []
                    }
                ]
            },
            {
                "type": "quick_search",
                "state": {
                    "value": ""  # Оставьте пустым для получения всех клиентов
                }
            }
        ]
    }

    response = await api.client_search(search_filter)
    clients = response.get("data", [])
    print(f"Найдено клиентов: {len(clients)}")

    if clients:
        # Пример 2: Получить полные данные первого клиента
        print("\n=== Данные клиента ===")
        client_id = clients[0]["id"]
        client_data = await api.get_client(client_id)
        print(f"Клиент: {client_data['data'].get('name')} {client_data['data'].get('surname')}")
        print(f"Телефон: {client_data['data'].get('phone')}")
        print(f"Email: {client_data['data'].get('email')}")

    # Пример 3: Получить категории услуг
    print("\n=== Категории услуг ===")
    categories = await api.get_service_categories()
    print(f"Категорий услуг: {len(categories.get('data', []))}")

    # Пример 4: Получить типы карт лояльности
    print("\n=== Типы карт лояльности ===")
    card_types = await api.get_loyalty_card_types()
    print(f"Типов карт: {len(card_types.get('data', []))}")

    # Пример 5: Получить записи за период
    print("\n=== Записи за период ===")
    filter_object = {
        'start_date': '01.04.2026',
        'end_date': '12.04.2026',
    }
    records = await api.get_records_list(filter_object)
    print(f"Записей за период: {len(records)}")


if __name__ == "__main__":
    asyncio.run(main())
