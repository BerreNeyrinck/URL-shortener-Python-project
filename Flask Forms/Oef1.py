# Python file (app.py):
from flask import Flask, request, render_template

app = Flask(__name__)

@app.route("/", methods=["GET"])
def visit():
    return render_template('greetings.html')

@app.route("/greet", methods=["POST", "GET"])
def greet():
    if(request.method == "POST"):
    # Use request.form for POST data
        fname = request.form.get('fname', 'Guest')
        lname = request.form.get('lname', '')
        return render_template('greeter.html', fname=fname, lname=lname)
    
    if(request.method == "GET"):
        return render_template('greeter.html', fname = request.args['fname'], lname = request.args['lname'])
