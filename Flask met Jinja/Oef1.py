from flask import render_template
from flask import Flask

app = Flask(__name__)

@app.route('/')
def onVisit(name=None):
    return render_template('pagecontents.txt')