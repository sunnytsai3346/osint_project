# src/utils/logger.py
import logging

class Logger:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            logging.basicConfig(level=logging.INFO)
            cls._instance.logger = logging.getLogger("OSINT")
        return cls._instance

    def get_logger(self):
        return self.logger
