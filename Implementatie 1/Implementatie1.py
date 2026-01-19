from flask import Flask

aliasses = {"123" : "www.youtube.com",
            "456" : "www.ap.be",
            "789" : "www.python.org"};


app = Flask(__name__)

@app.route("/")
def hello_world():
    return "<p>INDEXING PAGE!</p>"


@app.route("/shorturl/<key>")
def keyVisit(key):
    if(key in aliasses):
        return aliasses[key]
    else:
        return "<p>Alias bestaat niet!</p>"