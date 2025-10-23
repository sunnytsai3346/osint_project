# src/main.py
from src.collectors.collector_factory import CollectorFactory
from src.storage.sqlite_storage import SQLiteStorage
from src.processors.data_cleaner import RemoveNullsStrategy
from src.utils.logger import Logger

logger = Logger().get_logger()

def main():
    collector = CollectorFactory.create_collector("github")
    raw_data = collector.collect("octocat")
    logger.info(f"Raw data: {raw_data}")

    cleaner = RemoveNullsStrategy()
    clean_data = cleaner.clean(raw_data)
    logger.info(f"Clean data: {clean_data}")

    storage = SQLiteStorage()
    storage.save(clean_data)
    logger.info("Data saved successfully.")

if __name__ == "__main__":
    main()
