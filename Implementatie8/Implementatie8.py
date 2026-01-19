from flask import Flask, request, render_template
import sqlite3
import random
from logging.config import dictConfig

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
        'level': 'DEBUG', #Level..'level' tells us what gets and doesn't get logged info -> debug -> ect...
        'handlers': ['wsgi']
    }
})

con = sqlite3.connect("Mapping.db") #just creates DB if it doesn't exist GRABS GENERAL DATABASE OUTSIDE
cur = con.cursor()
cur.execute("CREATE TABLE IF NOT EXISTS URLS (shortURL, fulLURL)") #creates table if it doesn't exist yet,
res = cur.execute("SELECT * FROM URLS")

aliasses = dict(res.fetchall())
print(aliasses)
con.close()#causing problems


app = Flask(__name__)

errors = []

@app.errorhandler(404)
def page_not_found(error):
    app.logger.debug("Visited 404 page")
    return render_template('page_not_found.html'), 404


@app.route("/", methods=["POST","GET"])
def root():
    app.logger.debug("Visited home page")
    if request.method == "GET":
        randomASCII = ""

        for _ in range(0, 10): 
            y = random.randint(65, 90)
            randomASCII += chr(y)

        return render_template('index.html', aliasses=aliasses, errors=errors, randomASCII=randomASCII)
        
    else:
        shortURL = request.form.get('shortURL')
        fullURL = request.form.get('fullURL')

        aliasses[shortURL] = fullURL
        con = sqlite3.connect("Mapping.db") #just creates DB if it doesn't exist GRABS GENERAL DATABASE OUTSIDE
        cur = con.cursor()
        cur.execute(f"INSERT INTO URLS VALUES (?, ?)", (shortURL,fullURL)) 
        con.commit()
        con.close() #close connection

        randomASCII = ""
        for _ in range(0, 10):  #can be done using list comp- but it's already here so lets just keep it cause it works :)
            y = random.randint(65, 90)
            randomASCII += chr(y)

        if(shortURL == ""):
            errors.append("shortURL INPUT FIELD EMPTY!")
        if (fullURL == ""):
            errors.append("fullURL INPUT FIELD EMPTY!")
        return render_template('index.html', aliasses=aliasses, errors=errors, randomASCII=randomASCII)

@app.route("/shorturl/<key>")
def keyVisit(key):
    app.logger.debug(f"Visited {key} page")
    if(key in aliasses):
        return app.redirect(f"https://{aliasses[key]}") #VERANDER DIT!!! if (link.contains("://")) then normal else https://+url //just leave this for Impl-11
    else:
        return "<p>Alias bestaat niet!</p>"
