from flask import Flask, request, render_template

app = Flask(__name__)

@app.route("/") #, methods=["POST","GET"]
def root():
    return app.redirect("https://www.ap.be") #vergeet NIET HTTPS:// voor de URL te zetten! Anders denkt flask dat dit path relative is