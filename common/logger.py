import logging
import sys


def configure_logging(service_name: str, level: str = "INFO"):
    """
    Централизованная настройка логов для всех сервисов.
    """
    formatter = logging.Formatter(
        fmt=f"%(asctime)s | {service_name} | %(levelname)-8s | %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S"
    )

    console_handler = logging.StreamHandler(sys.stdout)
    console_handler.setFormatter(formatter)

    root_logger = logging.getLogger()
    root_logger.setLevel(level)

    root_logger.handlers = []
    root_logger.addHandler(console_handler)

    logging.getLogger("uvicorn.access").setLevel(logging.WARNING)