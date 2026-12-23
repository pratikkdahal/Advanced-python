import logging
import time

logging.basicConfig(
    level = logging.WARNING,
    format = "%(asctime)s: %(levelname)s: %(message)s",
    filename= 'a.log',
    filemode='w'
)
while True:
    print("Heartbeat Message.")
    time.sleep(3)
    logging.debug("THIS IS DEBUG MESSAGE")
    logging.info("THIS IS INFO MESSAGE")
    logging.warning("THIS IS WARNING MESSAGE")
    logging.error("ERROR MESSAGE!!!")
    logging.critical("SYSTEM IS CRITICAL!!!")