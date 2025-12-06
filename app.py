from flask import Flask, render_template, request, redirect, url_for
from db import getFootballers, addFootballer, updateFootballer, deleteFootballer

app = Flask(__name__, template_folder='website', static_folder='website/static')

@app.route('/')
def home():
    footballers = getFootballers()
    return render_template('home.html', Footballers=footballers)

@app.route("/add", methods=['POST'])
def add():
    fullname = request.form.get('fullname')
    date_of_birth = request.form.get('dob')
    position = request.form.get('position')
    kit_number = request.form.get('kitnumber')
    status = request.form.get('status')

    addFootballer(fullname, date_of_birth, position, kit_number, status)

    footballers = getFootballers()
    return render_template('home.html', Footballers=footballers)

@app.route("/update", methods=['POST'])
def update():
    id = request.form['id']
    button = request.form['saveOrDelete']

    if button == "save":
        fullname = request.form['fullname']
        dob = request.form['dob']
        position = request.form['position']
        kitnumber = request.form['kitnumber']
        status = request.form['status']
        updateFootballer(id, fullname, dob, position, kitnumber, status)
    elif button == "X":
        deleteFootballer(id)

    return redirect(url_for('home'))


if __name__ == "__main__":
    app.run(debug=True)
