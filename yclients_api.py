"""
YClients API Python Client
Асинхронный клиент для работы с API YClients
https://developers.yclients.com/
"""
import asyncio
import aiohttp
import datetime
from typing import Dict, Any, List, Optional


def datetime_parser(dt: str) -> datetime.datetime:
    """Парсер datetime в формате ISO8601"""
    a, b = dt.split('+')
    return datetime.datetime.strptime(a, "%Y-%m-%dT%H:%M:%S")


class YClientsAPI:
    """
    Асинхронный класс для работы с API YClients.

    Использование:
        api = YClientsAPI(
            token="your_bearer_token",
            company_id=123456,
            login="your_login",
            password="your_password",
            chain_id=789  # опционально
        )
        await api.auth()

        # Поиск клиентов
        clients = await api.client_search(search_filter)

        # Получение клиента
        client = await api.get_client(client_id)
    """

    def __init__(
        self,
        token: str,
        company_id: int,
        login: str,
        password: str,
        chain_id: Optional[int] = None
    ) -> None:
        """
        Инициализация клиента YClients API

        Args:
            token: Bearer токен для API
            company_id: ID компании в YClients
            login: Логин пользователя
            password: Пароль пользователя
            chain_id: ID сети (опционально, для работы с депозитами и картами лояльности)
        """
        self.base_api_url = "https://api.yclients.com/api/v1"
        self.company_id = company_id
        self.chain_id = chain_id
        self.login = login
        self.password = password
        self.headers = {
            "Accept": "application/vnd.yclients.v2+json",
            "Content-Type": "application/json",
            "Authorization": f"Bearer {token}",
        }

    async def auth(self) -> None:
        """
        Авторизация и получение user token.
        Необходимо вызвать перед работой с клиентами.
        """
        url = f"{self.base_api_url}/auth"
        data = {
            "login": self.login,
            "password": self.password
        }
        async with aiohttp.ClientSession() as session:
            async with session.post(url, headers=self.headers, json=data) as response:
                response_data = await response.json()
        self.headers["Authorization"] += f", User {response_data['data']['user_token']}"

    # ==================== КЛИЕНТЫ ====================

    async def client_search(self, search_object: Dict[str, Any]) -> Dict[str, Any]:
        """
        Поиск клиентов по фильтрам.
        https://developers.yclients.com/ru/#tag/Klienty/operation/Поиск%20клиентов

        Args:
            search_object: Объект поиска с параметрами:
                - page (int): Номер страницы
                - page_size (int): Количество записей на странице (макс. 200)
                - fields (List[str]): Поля для возврата
                - order_by (str): Поле для сортировки
                - order_by_direction (str): "ASC" или "DESC"
                - operation (str): "AND" или "OR"
                - filters (List[Dict]): Массив фильтров

        Returns:
            Dict с результатами поиска
        """
        url = f"{self.base_api_url}/company/{self.company_id}/clients/search"
        async with aiohttp.ClientSession() as session:
            async with session.post(url, headers=self.headers, json=search_object) as response:
                return await response.json()

    async def get_client(self, client_id: int) -> Dict[str, Any]:
        """
        Получить данные клиента по ID.
        https://developers.yclients.com/ru/#tag/Klienty/operation/Получить%20клиента

        Args:
            client_id: ID клиента

        Returns:
            Dict с данными клиента
        """
        url = f"{self.base_api_url}/client/{self.company_id}/{client_id}"
        async with aiohttp.ClientSession() as session:
            async with session.get(url, headers=self.headers) as response:
                return await response.json()

    async def update_client(self, client_id: int, client_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Обновить данные клиента.
        https://developers.yclients.com/ru/#tag/Klienty/operation/Редактировать%20клиента

        Args:
            client_id: ID клиента
            client_data: Данные для обновления

        Returns:
            Dict с обновленными данными клиента
        """
        url = f"{self.base_api_url}/client/{self.company_id}/{client_id}"
        async with aiohttp.ClientSession() as session:
            async with session.put(url, headers=self.headers, json=client_data) as response:
                return await response.json()

    async def create_client(self, client_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Создать нового клиента.
        https://developers.yclients.com/ru/#tag/Klienty/operation/Добавить%20клиента

        Args:
            client_data: Данные нового клиента

        Returns:
            Dict с данными созданного клиента
        """
        url = f"{self.base_api_url}/clients/{self.company_id}"
        async with aiohttp.ClientSession() as session:
            async with session.post(url, headers=self.headers, json=client_data) as response:
                return await response.json()

    async def get_clients_categories(self) -> Dict[str, Any]:
        """
        Получить категории клиентов.
        https://developers.yclients.com/ru/#tag/Kategorii/operation/Получить%20категории

        Returns:
            Dict с категориями клиентов
        """
        url = f"{self.base_api_url}/labels/{self.company_id}/1"
        async with aiohttp.ClientSession() as session:
            async with session.get(url, headers=self.headers) as response:
                return await response.json()

    # ==================== КАРТЫ ЛОЯЛЬНОСТИ ====================

    async def get_loyalty_card_types(self) -> Dict[str, Any]:
        """
        Получить типы карт лояльности.

        Returns:
            Dict с типами карт лояльности
        """
        url = f"{self.base_api_url}/loyalty/card_types/salon/{self.company_id}"
        async with aiohttp.ClientSession() as session:
            async with session.get(url, headers=self.headers) as response:
                return await response.json()

    async def get_client_loyalty_cards(self, client_phone: str) -> Dict[str, Any]:
        """
        Получить карты лояльности клиента по номеру телефона.

        Args:
            client_phone: Номер телефона клиента

        Returns:
            Dict с картами лояльности
        """
        if not self.chain_id:
            raise ValueError("chain_id required for this method")
        url = f"{self.base_api_url}/loyalty/cards/{client_phone}/{self.chain_id}/{self.company_id}"
        async with aiohttp.ClientSession() as session:
            async with session.get(url, headers=self.headers) as response:
                return await response.json()

    async def get_client_loyalty_cards_by_id(self, client_id: int) -> Dict[str, Any]:
        """
        Получить карты лояльности клиента по ID.

        Args:
            client_id: ID клиента

        Returns:
            Dict с картами лояльности
        """
        url = f"{self.base_api_url}/loyalty/client_cards/{client_id}"
        async with aiohttp.ClientSession() as session:
            async with session.get(url, headers=self.headers) as response:
                return await response.json()

    async def issue_loyalty_card_to_client(self, card_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Выдать карту лояльности клиенту.

        Args:
            card_data: Данные карты, например:
                {
                    'loyalty_card_type_id': 60263,
                    'client_phone': 79191111111,
                }

        Returns:
            Dict с данными выданной карты
        """
        url = f"{self.base_api_url}/loyalty/cards/{self.company_id}"
        async with aiohttp.ClientSession() as session:
            async with session.post(url, headers=self.headers, json=card_data) as response:
                return await response.json()

    async def add_transaction_to_loyalty_card(
        self,
        card_id: int,
        transaction_data: Dict[str, Any]
    ) -> Dict[str, Any]:
        """
        Добавить транзакцию на карту лояльности.

        Args:
            card_id: ID карты лояльности
            transaction_data: Данные транзакции, например:
                {
                    'amount': 500,
                    'title': 'Бонус за заполнение анкеты.',
                }

        Returns:
            Dict с данными транзакции
        """
        if not self.chain_id:
            raise ValueError("chain_id required for this method")
        url = f"{self.base_api_url}/chain/{self.chain_id}/loyalty/cards/{card_id}/manual_transaction"
        async with aiohttp.ClientSession() as session:
            async with session.post(url, headers=self.headers, json=transaction_data) as response:
                return await response.json()

    # ==================== SMS ====================

    async def run_sms_mailing(self, sms_text: str, client_ids: List[int]) -> Dict[str, Any]:
        """
        Отправить SMS рассылку клиентам.

        Args:
            sms_text: Текст SMS
            client_ids: Список ID клиентов

        Returns:
            Dict с результатом отправки
        """
        data = {
            'client_ids': client_ids,
            'text': sms_text
        }
        url = f"{self.base_api_url}/sms/clients/by_id/{self.company_id}"
        async with aiohttp.ClientSession() as session:
            async with session.post(url, headers=self.headers, json=data) as response:
                return await response.json()

    # ==================== ЗАПИСИ ====================

    async def _get_records_list(self, filter_object: Dict[str, Any]) -> Dict[str, Any]:
        """Внутренний метод для получения одной страницы записей"""
        url = f"{self.base_api_url}/records/{self.company_id}/"
        async with aiohttp.ClientSession() as session:
            async with session.get(url, headers=self.headers, params=filter_object) as response:
                return await response.json()

    async def get_records_list(self, filter_object: Dict[str, Any]) -> List[Dict[str, Any]]:
        """
        Получить список записей с автоматической пагинацией.
        https://developers.yclients.com/ru/#tag/Zapisi/operation/Получить%20список%20записей

        Args:
            filter_object: Объект фильтрации (start_date, end_date и т.д.)

        Returns:
            List всех записей
        """
        filter_object["count"] = 50
        filter_object["page"] = 0
        filter_object.setdefault("with_deleted", 0)
        filter_object.setdefault("include_consumables", 1)
        filter_object.setdefault("include_finance_transactions", 1)

        records_count = 0
        total_count = 1
        records_list = []

        while records_count < total_count:
            filter_object["page"] += 1
            response = await self._get_records_list(filter_object)
            records_list.extend(response["data"])
            records_count += len(response["data"])
            total_count = response["meta"]["total_count"]

        return records_list

    async def get_record(
        self,
        record_id: int,
        include_consumables: int = 1,
        include_finance_transactions: int = 1
    ) -> Dict[str, Any]:
        """
        Получить запись по ID.

        Args:
            record_id: ID записи

        Returns:
            Dict с данными записи
        """
        url = f"{self.base_api_url}/record/{self.company_id}/{record_id}"
        params = {
            "include_consumables": include_consumables,
            "include_finance_transactions": include_finance_transactions,
        }
        async with aiohttp.ClientSession() as session:
            async with session.get(url, headers=self.headers, params=params) as response:
                return await response.json()

    # ==================== ФИНАНСОВЫЕ ТРАНЗАКЦИИ ====================

    async def update_visit(
        self,
        visit_id: int,
        record_id: int,
        visit_data: Dict[str, Any]
    ) -> Dict[str, Any]:
        """
        Изменить визит.

        Args:
            visit_id: ID визита
            record_id: ID записи
            visit_data: Данные для изменения визита

        Returns:
            Dict с результатом запроса. Если API вернул пустое тело,
            возвращается служебная информация о статусе.
        """
        url = f"{self.base_api_url}/visits/{visit_id}/{record_id}"
        async with aiohttp.ClientSession() as session:
            async with session.put(url, headers=self.headers, json=visit_data) as response:
                if response.content_type == "application/json":
                    return await response.json()
                return {
                    "success": response.status < 400,
                    "status": response.status,
                    "data": None,
                }

    async def _get_finance_transactions(self, filter_object: Dict[str, Any]) -> Dict[str, Any]:
        """Внутренний метод для получения одной страницы транзакций"""
        url = f"{self.base_api_url}/transactions/{self.company_id}/"
        async with aiohttp.ClientSession() as session:
            async with session.get(url, headers=self.headers, params=filter_object) as response:
                return await response.json()

    async def get_finance_transactions(self, filter_object: Dict[str, Any]) -> List[Dict[str, Any]]:
        """
        Получить финансовые транзакции с автоматической пагинацией.
        https://developers.yclients.com/ru/#tag/Finansovye-tranzakcii/operation/Получить%20транзакции

        Args:
            filter_object: Объект фильтрации

        Returns:
            List всех транзакций
        """
        filter_object["count"] = 50
        filter_object["page"] = 0
        filter_object.setdefault("with_deleted", 0)

        records_count = 1
        transactions_list = []

        while records_count > 0:
            filter_object["page"] += 1
            response = await self._get_finance_transactions(filter_object)
            transactions_list.extend(response["data"])
            records_count = len(response['data'])

        return transactions_list

    async def get_finance_transaction(self, transaction_id: int) -> Dict[str, Any]:
        """
        Получить финансовую транзакцию по ID.

        Args:
            transaction_id: ID транзакции

        Returns:
            Dict с данными транзакции
        """
        url = f"{self.base_api_url}/finance_transactions/{self.company_id}/{transaction_id}"
        async with aiohttp.ClientSession() as session:
            async with session.get(url, headers=self.headers) as response:
                return await response.json()

    # ==================== УСЛУГИ ====================

    async def delete_finance_transaction(self, transaction_id: int) -> Dict[str, Any]:
        """
        Delete finance transaction by ID.

        Args:
            transaction_id: transaction ID

        Returns:
            Response payload or synthetic status info when API returns empty body.
        """
        url = f"{self.base_api_url}/finance_transactions/{self.company_id}/{transaction_id}"
        async with aiohttp.ClientSession() as session:
            async with session.delete(url, headers=self.headers) as response:
                if response.content_type == "application/json":
                    return await response.json()
                return {
                    "success": response.status < 400,
                    "status": response.status,
                    "data": None,
                }

    async def get_service_categories(self) -> Dict[str, Any]:
        """
        Получить категории услуг.
        https://developers.yclients.com/ru/#tag/Kategoriya-uslug

        Returns:
            Dict с категориями услуг
        """
        url = f"{self.base_api_url}/company/{self.company_id}/service_categories"
        async with aiohttp.ClientSession() as session:
            async with session.get(url, headers=self.headers) as response:
                return await response.json()

    async def get_service(self, service_id: int) -> Dict[str, Any]:
        """
        Получить услугу по ID.

        Args:
            service_id: ID услуги

        Returns:
            Dict с данными услуги
        """
        url = f"{self.base_api_url}/company/{self.company_id}/services/{service_id}"
        async with aiohttp.ClientSession() as session:
            async with session.get(url, headers=self.headers) as response:
                return await response.json()

    async def get_services(self) -> Dict[str, Any]:
        """
        Получить все услуги компании.

        Returns:
            Dict со всеми услугами
        """
        url = f"{self.base_api_url}/company/{self.company_id}/services/"
        async with aiohttp.ClientSession() as session:
            async with session.get(url, headers=self.headers) as response:
                return await response.json()

    # ==================== ПОЛЬЗОВАТЕЛИ ====================

    async def get_company_users(self) -> Dict[str, Any]:
        """
        Получить пользователей компании.
        https://developers.yclients.com/ru/#tag/Polzovateli-kompanii

        Returns:
            Dict с пользователями компании
        """
        url = f"{self.base_api_url}/company/{self.company_id}/users"
        async with aiohttp.ClientSession() as session:
            async with session.get(url, headers=self.headers) as response:
                return await response.json()

    async def get_staff_list(self) -> Dict[str, Any]:
        """
        Получить список сотрудников.

        Returns:
            Dict со списком сотрудников
        """
        url = f"{self.base_api_url}/company/{self.company_id}/staff/"
        async with aiohttp.ClientSession() as session:
            async with session.get(url, headers=self.headers) as response:
                return await response.json()

    # ==================== ДЕПОЗИТЫ ====================

    async def get_deposit_history(self, deposit_id: int) -> Dict[str, Any]:
        """
        Получить историю депозита.

        Args:
            deposit_id: ID депозита

        Returns:
            Dict с историей депозита
        """
        if not self.chain_id:
            raise ValueError("chain_id required for this method")
        url = f"{self.base_api_url}/deposits/chain/{self.chain_id}/deposit_history/{deposit_id}"
        async with aiohttp.ClientSession() as session:
            async with session.get(url, headers=self.headers) as response:
                return await response.json()

    async def get_client_deposits(self, client_id: int) -> Dict[str, Any]:
        """
        Получить депозиты клиента по ID.

        Args:
            client_id: ID клиента

        Returns:
            Dict с депозитами клиента
        """
        url = f"{self.base_api_url}/deposits/company/{self.company_id}/client/{client_id}"
        async with aiohttp.ClientSession() as session:
            async with session.get(url, headers=self.headers) as response:
                return await response.json()

    async def get_client_deposits_by_phone(self, client_phone: str) -> Dict[str, Any]:
        """
        Получить депозиты клиента по номеру телефона.

        Args:
            client_phone: Номер телефона клиента

        Returns:
            Dict с депозитами клиента
        """
        if not self.chain_id:
            raise ValueError("chain_id required for this method")
        url = f"{self.base_api_url}/deposits/chain/{self.chain_id}/phone/{client_phone}"
        async with aiohttp.ClientSession() as session:
            async with session.get(url, headers=self.headers) as response:
                return await response.json()

    # ==================== ПРОДАЖИ ====================

    async def get_sale_document(self, document_id: int) -> Dict[str, Any]:
        """
        Получить документ продажи по ID.

        Args:
            document_id: ID документа

        Returns:
            Dict с данными документа продажи
        """
        url = f"{self.base_api_url}/company/{self.company_id}/sale/{document_id}"
        async with aiohttp.ClientSession() as session:
            async with session.get(url, headers=self.headers) as response:
                return await response.json()
