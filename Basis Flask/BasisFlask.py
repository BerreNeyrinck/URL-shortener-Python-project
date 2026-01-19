from flask import Flask

app = Flask(__name__)
#flask --app name run

@app.route('/')
def index():
    with open('pagecontents.txt', 'r') as f:
        text = f.read()
    return text

@app.route('/hello')
def hello():
    return 'Hello, World'
