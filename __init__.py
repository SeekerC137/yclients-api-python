"""
YClients API Python Client
Асинхронный клиент для работы с API YClients
"""

from .yclients_api import YClientsAPI, datetime_parser

__version__ = "1.0.0"
__all__ = ["YClientsAPI", "datetime_parser"]
