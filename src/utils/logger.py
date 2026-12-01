import logging
import os


def get_logger(name=__name__, log_file="logs/pipeline.log"):
    os.makedirs(os.path.dirname(log_file), exist_ok=True)
    logger = logging.getLogger(name)
    logger.setLevel(logging.DEBUG)
    if not logger.handlers:                      # avoid duplicate lines when called twice
        fmt = logging.Formatter("%(asctime)s - %(name)s - %(levelname)s - %(message)s")
        fh = logging.FileHandler(log_file); fh.setFormatter(fmt); fh.setLevel(logging.DEBUG)
        ch = logging.StreamHandler(); ch.setFormatter(fmt); ch.setLevel(logging.INFO)
        logger.addHandler(fh); logger.addHandler(ch)
    return logger
