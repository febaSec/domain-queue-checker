import logging, sys, os

def setup_logging():
    # Creating a logger object and defining the filtering level
    logger = logging.getLogger("SSH_Health_Check")
    logger.setLevel(logging.DEBUG)

    # Defining logging format
    log_format = logging.Formatter(
        '%(asctime)s [%(levelname)s] %(message)s', 
        datefmt='%H:%M:%S'
    )

    # Creating file handler
    file_handler = logging.FileHandler("/app/logs/output.log", encoding="utf-8")
    file_handler.setLevel(logging.INFO)
    file_handler.setFormatter(log_format)

    # Creating console handler
    console_handler = logging.StreamHandler(sys.stdout)
    console_handler.setLevel(logging.INFO)
    console_handler.setFormatter(log_format)

    # Adding handlers to logger
    logger.addHandler(file_handler)
    logger.addHandler(console_handler)

    # Returning configured logger object to main file
    return logger
