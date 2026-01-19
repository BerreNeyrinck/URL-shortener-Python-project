from flask import Flask, request, render_template
import sqlite3
import random

con = sqlite3.connect("Mapping.db") #just creates DB if it doesn't exist GRABS GENERAL DATABASE OUTSIDE
cur = con.cursor()
cur.execute("CREATE TABLE IF NOT EXISTS URLS (shortURL, fulLURL)") #creates table if it doesn't exist yet,
res = cur.execute("SELECT * FROM URLS")

aliasses = dict(res.fetchall())
print(aliasses)
con.close()#causing problems


app = Flask(__name__)

errors = []


# data_Insert = [(key, value) for key, value in aliasses.items()] #list of tuples to use executeMany
# query = "INSERT INTO URLS (shortURL, fullURL) VALUES (?, ?)"
# cur.executemany(query,data_Insert) #INSERT entire alias DB in 1 go :) 1 TIME QUERY!!!
# con.commit() #never forget to commit INSERTS! Can lead to dumb mistakes..


@app.route("/", methods=["POST","GET"])
def root():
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
        cur.execute(f"INSERT INTO URLS VALUES ('{shortURL}', '{fullURL}')")
        con.commit()
        con.close() #close connection

        randomASCII = ""

        for _ in range(0, 10): 
            y = random.randint(65, 90)
            randomASCII += chr(y)

        if(shortURL == ""):
            errors.append("shortURL INPUT FIELD EMPTY!")
        if (fullURL == ""):
            errors.append("fullURL INPUT FIELD EMPTY!")
        return render_template('index.html', aliasses=aliasses, errors=errors, randomASCII=randomASCII)

@app.route("/shorturl/<key>")
def keyVisit(key):
    if(key in aliasses):
        return app.redirect(f"https://{aliasses[key]}") #MAKE LITERAL
    else:
        return "<p>Alias bestaat niet!</p>"
