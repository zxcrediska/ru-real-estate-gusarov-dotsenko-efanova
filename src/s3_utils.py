# сохранять и загружать таблицы в одну строчку без настроек

import logging
import os
import pandas as pd

# логи
logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s")

# настройки подключения к minio
STORAGE_OPTIONS = {
    "key": os.getenv("MINIO_ACCESS_KEY", "minioadmin"),
    "secret": os.getenv("MINIO_SECRET_KEY", "minioadmin"),
    "client_kwargs": {
        "endpoint_url": os.getenv("MINIO_ENDPOINT", "http://localhost:9000")
    },
}

# сохраняет таблицу в minio s3 (parquet)
def save_to_s3(df: pd.DataFrame, path: str) -> None:
    full_path = f"s3://real-estate/{path}"
    df.to_parquet(full_path, index=False, storage_options=STORAGE_OPTIONS)
    logging.info(f"Сохранено в {full_path}: {df.shape[0]} строк, {df.shape[1]} столбцов")

# загружает таблицу из minio s3
def load_from_s3(path: str) -> pd.DataFrame:
    full_path = f"s3://real-estate/{path}"
    df = pd.read_parquet(full_path, storage_options=STORAGE_OPTIONS)
    logging.info(f"Загружено из {full_path}: {df.shape[0]} строк, {df.shape[1]} столбцов")
    return df
