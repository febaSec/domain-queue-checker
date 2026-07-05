import time, os, redis
import requests
from logger import setup_logging

# Configure logging
log = setup_logging()

# Wait for Redis and producer work
time.sleep(5)

# Defining paths
REDIS_HOST = os.getenv("REDIS_HOST", "localhost")
redis_conn = redis.Redis(
    host=REDIS_HOST,
    decode_responses=True,
    socket_timeout=None
)

# Begining to do the work
log.info("Worker started, waiting for tasks...")
while True:
    try:
        task = redis_conn.brpop("domains_for_research", timeout=0)
        if task:
            domain = task[1]
            try:
                response = requests.get(f"https://{domain}", timeout=5)
                log.info(f"{domain} - Status: {response.status_code}")
            except Exception as req_err:
                log.error(f"{domain} -> Failed: {str(req_err).split(" ")[0:4]}")
    except redis.ConnectionError as redis_err:
        log.warning(f"The redis error was ocurred: {redis_err}")
        time.sleep(5)
