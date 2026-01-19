from flask import Flask, request, render_template
import sqlite3

con = sqlite3.connect("Mapping.db") #just creates DB if it doesn't exist
cur = con.cursor()
cur.execute("CREATE TABLE IF NOT EXISTS URLS (shortURL, fulLURL)") #creates table if it doesn't exist yet,

app = Flask(__name__)

aliasses = {}
errors = []

# data_Insert = [(key, value) for key, value in aliasses.items()] #list of tuples to use executeMany
# query = "INSERT INTO URLS (shortURL, fullURL) VALUES (?, ?)"
# cur.executemany(query,data_Insert) #INSERT entire alias DB in 1 go :) 1 TIME QUERY!!!
# con.commit() #never forget to commit INSERTS! Can lead to dumb mistakes..


res = cur.execute("SELECT * FROM URLS")

aliasses = dict(res.fetchall())
print(aliasses)

@app.route("/", methods=["POST","GET"])
def root():
    if request.method == "GET":
        print(aliasses)
        return render_template('index.html', aliasses=aliasses, errors=errors)
        
    else:
        shortURL = request.form.get('shortURL')
        fullURL = request.form.get('fullURL')

        aliasses[shortURL] = fullURL
        print(aliasses)

        if(shortURL == ""):
            errors.append("shortURL INPUT FIELD EMPTY!")
        if (fullURL == ""):
            errors.append("fullURL INPUT FIELD EMPTY!")
        return render_template('index.html', aliasses=aliasses, errors=errors)

@app.route("/shorturl/<key>")
def keyVisit(key):
    if(key in aliasses):
        return aliasses[key]
    else:
        return "<p>Alias bestaat niet!</p>"
