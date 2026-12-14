import logging


logging.basicConfig(level=logging.INFO, filename=".log",filemode="a",format="%(asctime)s - %(levelname)s - %(message)s")
logger = logging.getLogger("ObjectLogger")