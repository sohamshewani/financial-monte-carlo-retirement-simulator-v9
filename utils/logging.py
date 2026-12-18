import logging
from config import config

def setup_logging() -> logging.Logger:
    logger = logging.getLogger('financial_simulator')
    logger.setLevel(getattr(logging, config.logging_level.upper()))
    formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
    ch = logging.StreamHandler()
    ch.setFormatter(formatter)
    logger.addHandler(ch)
    return logger