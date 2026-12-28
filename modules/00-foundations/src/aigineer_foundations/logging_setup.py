"""Standard Python logging setup."""

import logging


def get_logger(name: str = "aigineer", level: str = "INFO") -> logging.Logger:
    """Siapkan logger terstruktur yang aman dipanggil berkali-kali."""
    logger = logging.getLogger(name)
    logger.setLevel(level.upper())

    if not logger.handlers:
        handler = logging.StreamHandler()
        formatter = logging.Formatter(
            fmt="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
            datefmt="%Y-%m-%d %H:%M:%S",
        )
        handler.setFormatter(formatter)
        logger.addHandler(handler)

    return logger
