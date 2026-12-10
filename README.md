# Анализ продаж недвижимости в России — Гусаров, Доценко, Ефанова

Репозиторий командного проекта по анализу сделок с недвижимостью в РФ (2024–2026 гг.).

Что уже настроено и для чего это нужно

• docker-compose.yml — нужен для запуска всей инфраструктуры проекта в изолированных контейнерах на любом компьютере без ручной настройки Linux и баз данных. Поднимает сразу три сервиса:
• MinIO S3 (localhost:9001) — локальное объектное хранилище (аналог Amazon S3), куда мы складываем таблицы между этапами обработки;
• Apache Airflow (localhost:8080) — оркестратор для запуска .py скриптов по расписанию и контроля выполнения задач;
• PostgreSQL — служебная база данных, в которой Airflow хранит историю запусков и статусы задач.
• src/s3_utils.py — общий модуль для работы с хранилищем MinIO S3 и логированием. Нужен, чтобы каждый участник мог сохранять и загружать таблицы в одну строчку кода, не прописывая каждый раз адреса и пароли.
• requirements.txt — список необходимых Python-библиотек (pandas, boto3, s3fs, pyarrow, requests, scikit-learn, catboost, shap), которые автоматически устанавливаются при запуске Airflow.
• .env.example — шаблон с логинами, паролями и настройками портов для Docker.
• Папки dags/, src/, notebooks/, plugins/ — каркас проекта для разделения черновиков (notebooks/), чистого кода (src/) и пайплайнов (dags/).
• Папки data/ и logs/ (в .gitignore) — локальные папки для исходного CSV-файла и логов Airflow, которые не загружаются на GitHub.

Как этим пользоваться (инструкция для команды)


1. Склонировать проект и создать файл настроек .env

Выполните в терминале (PowerShell):
powershell
git clone https://github.com/zxcrediska/ru-real-estate-gusarov-dotsenko-efanova.git
cd ru-real-estate-gusarov-dotsenko-efanova
Copy-Item .env.example .env
Используйте код с осторожностью.

2. Запустить MinIO и Airflow (Нужен vpn будет, я использовал warp он бесплатный)

Откройте Docker Desktop, дождитесь его запуска и выполните в терминале:
powershell
docker compose up -d
Используйте код с осторожностью.
Чтобы остановить контейнеры после работы: docker compose stop.

3. Создать бакет в MinIO S3 (делается один раз)

1. Перейдите в браузере по адресу http://localhost:9001.
2. Войдите под логином minioadmin и паролем minioadmin.
3. Зайдите в Buckets → Create Bucket и создайте бакет с именем real-estate.

4. Проверить интерфейс Airflow

1. Перейдите по адресу http://localhost:8080.
2. Войдите под логином admin и паролем admin.

5. Как загружать и скачивать таблицы в Python через s3_utils.py

В любом .py скрипте или ноутбуке используйте готовые функции (они сами подключатся к MinIO и запишут логи):
python
from src.s3_utils import save_to_s3, load_from_s3

# сохранить DataFrame в бакет real-estate (формат parquet)
save_to_s3(df, "raw/transactions.parquet")

# загрузить DataFrame обратно из бакета real-estate
df = load_from_s3("raw/transactions.parquet")
Используйте код с осторожностью.

6. Как работать в Git

Перед началом своей задачи создавайте отдельную ветку от main:
powershell
git checkout main
git pull origin main
git checkout -b feature/название-задачи
Используйте код с осторожностью.