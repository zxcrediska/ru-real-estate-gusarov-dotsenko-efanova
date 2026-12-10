Анализ продаж недвижимости в России — Гусаров, Доценко, Ефанова

Проект по анализу сделок с недвижимостью в России (2024–2026 гг.).

Что уже есть в проекте и зачем это нужно

• docker-compose.yml — запускает нужные программы одной командой, чтобы никому не пришлось устанавливать и настраивать их вручную:

	• MinIO S3 (localhost:9001) — хранилище для наших таблиц (чтобы не кидать тяжелые файлы друг другу и не грузить их в GitHub);

	• Airflow (localhost:8080) — программа, которая будет запускать наши скрипты по очереди и следить, чтобы ничего не сломалось;

	• PostgreSQL — внутренняя база для работы самого Airflow (трогать её не нужно).
    
• src/s3_utils.py — готовый файл для работы с MinIO. Нужен, чтобы сохранять и скачивать таблицы в одну строчку без постоянной настройки паролей и адресов.

• requirements.txt — список библиотек Python (pandas, catboost, shap и др.), которые сами ставятся при запуске.

• .env.example — шаблон с логинами и паролями.

• Папки dags/, src/, notebooks/, plugins/ — структура проекта (в notebooks/ делаем черновики и графики, в src/ — чистый код, в dags/ — запуск для Airflow).

• Папки data/ и logs/ — скрыты от GitHub. В data/ кладем исходный CSV-файл со сделками у себя на компьютере.

# Как всё запустить и пользоваться


1. Скачать проект и создать файл с паролями

Открой терминал (PowerShell) и введи по очереди:
powershell
git clone https://github.com/zxcrediska/ru-real-estate-gusarov-dotsenko-efanova.git
cd ru-real-estate-gusarov-dotsenko-efanova
Copy-Item .env.example .env
Используйте код с осторожностью.

2. Запустить MinIO и Airflow

Открой программу Docker Desktop, дождись, пока она загрузится, и введи в терминале:
powershell
docker compose up -d
Используйте код с осторожностью.
(Когда закончишь работу, остановить можно командой docker compose stop).

3. Создать папку (бакет) в MinIO (делается один раз)

1. Открой в браузере http://localhost:9001.
2. Введи логин minioadmin и пароль minioadmin.
3. Зайди в Buckets → Create Bucket, впиши название real-estate и нажми создать.

4. Проверить Airflow

1. Открой в браузере http://localhost:8080.
2. Введи логин admin и пароль admin.

5. Как сохранять и загружать таблицы в коде

В любом своём файле подключай функции из src/s3_utils.py:
python
from src.s3_utils import save_to_s3, load_from_s3

# сохранить таблицу в MinIO
save_to_s3(df, "raw/transactions.parquet")

# загрузить таблицу из MinIO
df = load_from_s3("raw/transactions.parquet")
Используйте код с осторожностью.

6. Как заливать свой код в GitHub

Не пиши сразу в ветку main. Перед работой создай свою ветку:
powershell
git checkout main
git pull origin main
git checkout -b feature/название-твоей-задачи
Используйте код с осторожностью.