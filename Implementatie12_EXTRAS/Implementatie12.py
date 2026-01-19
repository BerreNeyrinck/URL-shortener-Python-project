from flask import Flask, request, render_template, redirect
import sqlite3
import random
from logging.config import dictConfig
from functools import wraps
from collections import OrderedDict
import validators
import qrcode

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
        'level': 'DEBUG',
        'handlers': ['wsgi']
    }
})

cache = OrderedDict()
found = False
# Decorator for caching recent calls
def remember_recent_calls(f):
    
    @wraps(f)
    def wrapper(key):        
        if key in cache:  # If the key is in the cache
            app.logger.debug("CACHE SEEN AND USED!")
            found = True
            return redirect(f"https://{cache[key]}")  # Redirect to found URL
        
        # If not in cache, call the original function to get the URL
        fullURL = f(key)
        
        if fullURL:
            cache[key] = fullURL
            if len(cache) > 5:
                cache.popitem(last=False)
        if fullURL:
            return redirect(f"https://{fullURL}")
        else:
            return render_template('page_not_found.html'), 404
    found = False
    return wrapper


# def log_inputs_and_exceptions(logger):
#     def inner(f):
#         print("INSIDE INNER LOG FUNCTION")
#         def wrapper(*args, **kwargs):
#             print("AAAAAAAAAAAAAA")
#             logger.debug(f.__name__)
#             print(f.__name__)
#             logger.debug(*args, **kwargs)
#         return wrapper
#     return inner

def log_execution(logger):
    print("decorator used")
    def decorator(func):
        @wraps(func)  
        def wrapper(*args, **kwargs):
            print("decorator got inside wrapper")
            logger.debug(func.__name__)
            logger.debug(*args, **kwargs)
            result = func(*args, **kwargs)
            return result
        try:
            pass
        except Exception as e:
            logger.warning(e)
        return wrapper
    return decorator

app = Flask(__name__)

errors = []

# Set up DB
with sqlite3.connect("Mapping.db") as con:
    cur = con.cursor()
    cur.execute("CREATE TABLE IF NOT EXISTS URLS (shortURL TEXT PRIMARY KEY, fullURL TEXT)") 
    con.commit()
    res = cur.execute("SELECT * FROM URLS")

    aliasses = dict(res.fetchall()) #wordt gewoon gebruikt om de momentele shorturls al voor te stellen.

@app.errorhandler(404)
def page_not_found(error):
    app.logger.debug("Visited 404 page")
    return render_template('page_not_found.html'), 404

@app.route("/", methods=["POST", "GET"])
@log_execution(app.logger)
def root():
    app.logger.debug("Visited home page")
    if request.method == "GET":
        randomASCII = "".join(chr(random.randint(65, 90)) for _ in range(10))
        return render_template('index.html', aliasses=aliasses, errors=errors, randomASCII=randomASCII)
    else:
        shortURL = request.form.get('shortURL')
        fullURL = request.form.get('fullURL')

        if shortURL == "":
            errors.append("shortURL INPUT FIELD EMPTY!")
        if fullURL == "":
            errors.append("fullURL INPUT FIELD EMPTY!")
        
        if shortURL and fullURL and validators.domain(fullURL): #shortURL is always true:
            try:
                img = qrcode.make(fullURL)
                type(img)  # qrcode.image.pil.PilImage
                img.save(f"static/QR-codes/{shortURL}.png")

                with sqlite3.connect("Mapping.db") as con:
                    cur = con.cursor()
                    cur.execute("INSERT INTO URLS (shortURL, fullURL) VALUES (?, ?)", (shortURL, fullURL))
                    con.commit()
            except sqlite3.IntegrityError: #checks of die insert mogelijk is (aangezien shortURL een primary key is zal dit ineens een warning gooien)
                errors.append(f"Alias '{shortURL}' already exists!")
        
        randomASCII = "".join(chr(random.randint(65, 90)) for _ in range(10))
        return render_template('index.html', aliasses=aliasses,errors=errors, randomASCII=randomASCII)

@remember_recent_calls
def fetch_full_url(key):
    if found == False:
        app.logger.debug(f"Fetching full URL for key: {key}")
        with sqlite3.connect("Mapping.db") as con:
            cur = con.cursor()
            cur.execute("SELECT fullURL FROM URLS WHERE shortURL = ?", (key,)) 
            result = cur.fetchone()
        return result[0] if result else None


@app.route("/shorturl/<key>")
def keyVisit(key):
    app.logger.debug(f"Visited {key} page")
    return fetch_full_url(key)  # This will go through the caching system

