from flask_wtf import FlaskForm  #导入wtf表单功能
from wtforms import StringField, SubmitField, PasswordField
from wtforms.validators import DataRequired, Length, Email, InputRequired, EqualTo

class LoginForm(FlaskForm):
    name = StringField(label='Name:', validators=[DataRequired()])
    password = PasswordField(label='Password:', validators=[DataRequired(), Length(min=6, max=128, message='Password must be at least 6 characters long')])
    submit = SubmitField(label='Login in')

class RegisterForm(FlaskForm):
    """
    注册表单类
    """
    # StringField 文本输入框，必填，用户名长度为4到25之间，占位符
    username = StringField('用户名&emsp;', validators=[Length(min=4, max=25)],
                           render_kw={'placeholder': '请输入用户名'})

    # Email格式
    email = StringField('邮箱地址', validators=[Email()],
                        render_kw={'placeholder': '请输入邮箱地址'})

    # PasswordField，密码输入框，必填
    password = PasswordField('密&emsp;&emsp;码', validators=[InputRequired()],
                             render_kw={'placeholder': '请输入密码'})

    # 确认密码，必须和密码一致
    password2 = PasswordField('确认密码', validators=[InputRequired(),
                              EqualTo('password', '两次密码要一致')])




    # SubmitField，Submit按钮
    submit = SubmitField('提交')

