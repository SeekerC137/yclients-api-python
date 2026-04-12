# Инструкция по интеграции YClients API в существующие проекты

## Способ 1: Git Submodule (Рекомендуется)

Этот способ позволяет держать код API в одном месте и автоматически получать обновления.

### Добавление submodule в проект

```bash
# Перейдите в корень вашего проекта
cd C:\github\your-project

# Добавьте submodule
git submodule add C:\github\yclients-api-python yclients_api_python

# Или если вы загрузите репозиторий на GitHub:
git submodule add https://github.com/your-username/yclients-api-python.git yclients_api_python

# Зафиксируйте изменения
git add .gitmodules yclients_api_python
git commit -m "Add YClients API submodule"
```

### Использование в коде

```python
# В вашем проекте
from yclients_api_python import YClientsAPI

# Или если вы храните конфиг отдельно
from config import YCLIENTS_TOKEN, YCLIENTS_CID, YCLIENTS_LOGIN, YCLIENTS_PASSWORD, YCLIENTS_CHAIN_ID

api = YClientsAPI(
    token=YCLIENTS_TOKEN,
    company_id=YCLIENTS_CID,
    login=YCLIENTS_LOGIN,
    password=YCLIENTS_PASSWORD,
    chain_id=YCLIENTS_CHAIN_ID
)

await api.auth()
```

### Обновление submodule

```bash
# Получить последние изменения из yclients-api-python
cd C:\github\your-project
git submodule update --remote yclients_api_python
git add yclients_api_python
git commit -m "Update YClients API submodule"
```

## Способ 2: Прямая ссылка на локальный репозиторий

Если вы не хотите использовать submodules, можете добавить путь к репозиторию в sys.path:

```python
import sys
sys.path.insert(0, r'C:\github\yclients-api-python')

from yclients_api import YClientsAPI
```

## Способ 3: Символическая ссылка (symlink)

```bash
# Windows (требуются права администратора)
cd C:\github\your-project
mklink /D yclients_api_python C:\github\yclients-api-python

# Linux/Mac
cd /path/to/your-project
ln -s /path/to/yclients-api-python yclients_api_python
```

## Миграция существующих проектов

### Для moderato-scripts

```bash
cd C:\github\moderato-scripts

# Добавьте submodule
git submodule add C:\github\yclients-api-python yclients_api_python

# Обновите импорты в файлах
# Было:
# from yclients.yclients_api import YClientsAPI

# Стало:
# from yclients_api_python import YClientsAPI
```

### Для moderato-staff-bot

```bash
cd C:\github\moderato-staff-bot

# Добавьте submodule
git submodule add C:\github\yclients-api-python yclients_api_python

# Обновите импорты
# Было:
# from pipes.yclients_api import YClientsAPI

# Стало:
# from yclients_api_python import YClientsAPI
```

### Для rfm-analysis-clients-segmentation

```bash
cd C:\github\rfm-analysis-clients-segmentation

# Добавьте submodule
git submodule add C:\github\yclients-api-python yclients_api_python

# Обновите импорты
# Было:
# from yclients.yclients_api import YClientsAPI

# Стало:
# from yclients_api_python import YClientsAPI
```

## Пример обёртки для совместимости

Если вы хотите минимизировать изменения в существующем коде, создайте файл-обёртку:

```python
# yclients/yclients_api.py (в вашем проекте)
"""
Обёртка для обратной совместимости
"""
import sys
sys.path.insert(0, r'C:\github\yclients-api-python')

from yclients_api import YClientsAPI as _YClientsAPI
from config import YCLIENTS_TOKEN, YCLIENTS_CID, YCLIENTS_LOGIN, YCLIENTS_PASSWORD, YCLIENTS_CHAIN_ID


class YClientsAPI(_YClientsAPI):
    """Обёртка с автоматической инициализацией из config"""
    def __init__(self):
        super().__init__(
            token=YCLIENTS_TOKEN,
            company_id=YCLIENTS_CID,
            login=YCLIENTS_LOGIN,
            password=YCLIENTS_PASSWORD,
            chain_id=YCLIENTS_CHAIN_ID
        )
```

Тогда ваш существующий код продолжит работать без изменений:

```python
from yclients.yclients_api import YClientsAPI

api = YClientsAPI()
await api.auth()
```

## Клонирование проекта с submodules

Когда кто-то клонирует ваш проект с submodules:

```bash
# Вариант 1: Клонировать с submodules сразу
git clone --recurse-submodules https://github.com/your-username/your-project.git

# Вариант 2: Если уже склонировали без submodules
git clone https://github.com/your-username/your-project.git
cd your-project
git submodule init
git submodule update
```

## Преимущества централизованного подхода

1. **Единый источник правды** - все изменения в API делаются в одном месте
2. **Легкое обновление** - обновили один репозиторий, все проекты получают изменения
3. **Версионирование** - можно зафиксировать конкретную версию API для каждого проекта
4. **Меньше дублирования кода** - не нужно копировать один и тот же код в разные проекты
5. **Проще тестировать** - тесты пишутся один раз для API клиента
