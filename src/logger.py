"""
Módulo de logging configurado para o Icon Forge.
"""

import logging
import sys
from pathlib import Path
from datetime import datetime


def setup_logger(name: str = "icon-forge", level: int = logging.INFO) -> logging.Logger:
    """
    Configura e retorna um logger.

    Args:
        name: Nome do logger
        level: Nível de logging

    Returns:
        Logger configurado
    """
    # Criar diretório de logs
    log_dir = Path(__file__).resolve().parent.parent / "logs"
    log_dir.mkdir(exist_ok=True)

    # Nome do arquivo de log com data
    log_file = log_dir / f"icon_forge_{datetime.now().strftime('%Y%m%d')}.log"

    # Configurar logger
    logger = logging.getLogger(name)
    logger.setLevel(level)

    # Remover handlers existentes
    logger.handlers.clear()

    # Formato das mensagens
    formatter = logging.Formatter(
        '%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        datefmt='%Y-%m-%d %H:%M:%S'
    )

    # Handler para arquivo
    file_handler = logging.FileHandler(log_file, encoding='utf-8')
    file_handler.setLevel(level)
    file_handler.setFormatter(formatter)
    logger.addHandler(file_handler)

    return logger


# Logger global
logger = setup_logger()
