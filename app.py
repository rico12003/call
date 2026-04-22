from flask import Flask, render_template, request
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime, timezone

app = Flask(__name__)

app.secret_key = 'tghghfjh'

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///dogs.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)


class Dog(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    breed = db.Column(db.String(100), nullable=False)

    name = db.Column(db.String(100), nullable=False)

    age = db.Column(db.Integer)


@app.route('/')
def home():
    return render_template("home.html")


@app.route('/dogs')
def show_dogs():

    dogs = Dog.query.all()
    return render_template("dogs.html", dogs=dogs)


@app.route('/form', methods=['GET', 'POST'])
def form():
    if request.method == 'POST':
        name = request.form['name']
        breed = request.form['breed']
        age = request.form['age']

        try:
            new_dog = Dog(
                name=name,
                breed=breed,
                age=age,
            )
            db.session.add(new_dog)
            db.session.commit()
        except Exception as e:
            db.session.rollback()
            error = "a error occurred while saving to the database"
            return render_template('form.html', error=error)

        return render_template('result.html', name=name, breed=breed, age=age)
    return render_template('form.html')


with app.app_context():
    db.create_all()

if __name__ == '__main__':
    app.run(debug=True)
