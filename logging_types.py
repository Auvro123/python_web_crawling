import logging

# logging.basicConfig(filename='testo.log',level=logging.INFO)
#logging.basicConfig(filename='test.log',filemode='w',level=logging.INFO)

logging.basicConfig(format='%(asctime)s %(message)s ',datefmt='%d/%m/%Y %I:%M:%S %p')

logging.debug("This is debug log")
logging.info("This is info log")
logging.warning("This is warning log")
logging.error("This is error log")
# logging.critical("This is critical log")
