from logging.config import dictConfig
import logging
from flask import *

dictConfig({
    'version': 1,
    'formatters': {'default': {
        'format': '[%(asctime)s] %(levelname)s in %(module)s: %(message)s',
    }},
    'handlers': {'wsgi': {
        'class': 'logging.StreamHandler',
        'stream': 'ext://flask.logging.wsgi_errors_stream',
        'formatter': 'default'
    }},
    'root': {
        'level': 'DEBUG', #Level..'level' tells us what gets and doesn't get logged debug -> release -> ect...
        'handlers': ['wsgi']
    }
})



app = Flask(__name__)

while(True):
    print("wat wil je loggen?")
    print("1. een diagnostisch bericht")
    print("2. nuttige informatie")
    print("3. een waarschuwingsg")
    print("4. een foutmeldin")

    UserInput = input()

    if(input == 1):
        with open("keuzemenu.log", "w") as k:
            # Writing data to a file
            k.writelines(f"{logging.debug("DIAGNOSTIC MESSAGE")} \n")
    elif(input == 2):
        with open("keuzemenu.log", "w") as k:
            # Writing data to a file
            k.writelines(f"{logging.info("INFO MESSAGE SENT")} \n")
    elif(input == 3):
        with open("keuzemenu.log", "w") as k:
            # Writing data to a file
            k.writelines(f"{logging.warning("WARNING SENT")} \n")
    else:
        with open("keuzemenu.log", "w") as k:
            # Writing data to a file
            k.writelines(f"{logging.error("ERROR MESSAGE SENT")} \n")

    #I don't have a "if user doesn't choose 1-4 give info message about level but I am lazy I do (hopefully) understand it though :)"