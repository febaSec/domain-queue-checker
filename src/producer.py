import time, os, redis
from logger import setup_logging

# Configure logging
log = setup_logging()

# Wait for Redis 
time.sleep(5)

# Defining paths
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DOMAINS_PATH = os.path.join(BASE_DIR, "domains.txt")

# Configure Redis connection
REDIS_HOST = os.getenv("REDIS_HOST", "localhost")
redis_conn = redis.Redis(host=REDIS_HOST, port=6379, decode_responses=True)
redis_list = "domains_for_research"

# Adding a list of tasks in Redis
log.info(f"Producer began to add tasks to the list...\n")
with open(DOMAINS_PATH, "r") as domains:
    for domain in domains:
        domain = domain.strip()
        
        log.info(f"Adding the [{domain}] domain to {redis_list} queue")
        tries = 3
        while tries:
            try:
                redis_conn.lpush(redis_list, domain)
                break
            except redis.ConnectionError as redis_err:
                log.warning(f"The redis error was ocurred: {redis_err}")
                tries -= 1
                time.sleep(10)
                

log.info(f"The producer has completed the addition of tasks.")

