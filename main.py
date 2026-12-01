from datetime import timedelta
from flask import Flask, session, redirect, url_for, render_template
from forms import LoginForm
from models import User, Score,db

app = Flask(__name__)
app.config['SECRET_KEY'] = '123456'
app.config['PERMANENT_SESSION_LIFETIME'] = timedelta(minutes=30)   # 登录 30 分钟后过期
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///school.db'      # 三个斜杠：相对 instance 目录
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db.init_app(app)


@app.route('/')
def index():
    return redirect(url_for('login'))


@app.route('/login', methods=['GET', 'POST'])
def login():
    error = ''
    form = LoginForm()
    if form.validate_on_submit():

        username = form.name.data
        password = form.password.data
        user = User.query.filter_by(user_id=username, password=password).first()
        if user:
            session['username'] = user.score.name if user.score else user.user_id
            session['user_id'] = user.user_id          # 学号写进 session
            session.permanent = True
            return redirect(url_for('home'))
        else:
            error = '用户名密码错误'
    return render_template('form.html', form=form, error=error)


@app.route('/score')
def score():
    user_id = session.get('user_id')                  # 从 session 读学号
    if not user_id:
        return redirect(url_for('login'))
    user_report = Score.query.filter_by(user_id=user_id).first()
    if not user_report:
        return redirect(url_for('login'))
    return render_template('score.html', user=user_report, user_id=user_id)


@app.route('/welcome')
def home():
    username = session.get('username')
    if not username:
        return redirect(url_for('login'))
    return render_template('welcome.html', name=username)


if __name__ == '__main__':
    app.run(debug=True)
