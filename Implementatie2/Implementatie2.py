from flask import Flask, request, render_template

aliasses = {"123" : "www.youtube.com",
            "456" : "www.ap.be",
            "789" : "www.python.org"}
errors = []

app = Flask(__name__)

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

#get request = .args
#post = .forms
