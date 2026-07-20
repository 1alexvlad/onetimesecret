# OneTimeSecret

# Приложение позволяющее посмотреть секретный текст только **ОДИН РАЗ**.  
## Приложение похоже на  <a href="https://onetimesecret.com/" target="_blank">onetimesecret</a>


### Предварительные требования
- Установленный [Docker](https://docs.docker.com/get-docker/)

###  Быстрый старт
1. Клонировать репозиторий
```
git clone https://github.com/1alexvlad/onetimesecret.git
```
2. Запустить проект
```
docker-compose up -d
```
3. После запуска приложение будет доступно по адресу
```
http://localhost:8000/docs
```

## Ручки
### secrets/ (post) - Принимаеи текст и количество дней, в теченеи которого времени будет хранится данные и хэширует их. Отдает uuid 
### secrets/{secret_id} (get) - Принимает uuid расшифровывает их и показывает результат только один раз. 

## Используемые технологии


- **Python 3.14+** + **FastAPI** - веб-фреймворк
- **Redis** - хранилище данных
- **Fernet (Cryptography)** - шифрование
- **Docker** + **Docker Compose** - контейнеризация
- **uv** - менеджер пакетов

## Структура папок 
```
app/
│── main.py          # Точка входа
├── routers.py       # Эндпоинты API
├── schemas.py       # Pydantic модели
└── dependencies.py  # Зависимости
.env                 # Переменные окружения
.gitignore           # Файлы которые игнорируем
.python-version      # Версия Python для проекта
docker-compose.yml   # Docker Compose конфиг
Dockerfile           # Docker образ
pyproject.toml       # Зависимости
README.md            # Документация
uv.lock              # Файл блокировки версий
```