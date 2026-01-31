from flask import Flask, render_template, request, redirect, url_for, session
from models import db, Exercise, User

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///fitness.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['SECRET_KEY'] = 'fitness_pro_2026'
db.init_app(app)

@app.route('/')
def start():
    return redirect(url_for('signup'))

@app.route('/signup', methods=['GET', 'POST'])
def signup():
    if request.method == 'POST':
        new_user = User(
            fullname=request.form['fullname'],
            email=request.form['email'],
            password=request.form['password'],
            gender=request.form['gender']
        )
        db.session.add(new_user)
        db.session.commit()
        session['user_name'] = new_user.fullname
        return redirect(url_for('index'))
    return render_template('signup.html')

@app.route('/home')
def index():
    user_name = session.get('user_name', 'Athlete')
    return render_template('index.html', user_name=user_name)

@app.route('/calculator')
def calculator():
    return render_template('calculator.html')

@app.route('/systems')
def systems():
    return render_template('systems.html')

@app.route('/exercises/<location>')
def exercises(location):
    muscle_group = request.args.get('muscle')
    if muscle_group:
        items = Exercise.query.filter_by(location=location, muscle=muscle_group).all()
    else:
        items = Exercise.query.filter_by(location=location).all()
    return render_template('exercises.html', items=items, location=location)

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True)