from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate

db = SQLAlchemy()



# 定义用户模型
class User(db.Model):
    # 表的名字
    __tablename__ = 'users'

    # 表的结构（字段结构）
    id = db.Column(db.Integer, primary_key=True)                     # 主键，自增
    user_id = db.Column(db.String(13), unique=True, nullable=False)  # 13位学号，唯一，不可为空
    password = db.Column(db.String(100), nullable=False)             # 密码，不可为空

    # 定义与Score表的一对一关系
    # backref：可以用于查询反向关联的数据，此处可以反向查询user
    # cascade参数用于指定级联操作的行为，可以在删除或修改主模型时同时操作关联模型。
    score = db.relationship('Score',
                            backref='user',
                            uselist=False,
                            cascade='all, delete-orphan')


# 定义成绩模型
class Score(db.Model):
    # 表的名字
    __tablename__ = 'scores'

    # 表的结构（字段结构）
    id = db.Column(db.Integer, primary_key=True)                     # 主键，自增
    user_id = db.Column(db.String(13), db.ForeignKey('users.user_id'), nullable=False)
    name = db.Column(db.String(50), nullable=False)                  # 姓名，不可为空
    math = db.Column(db.Integer, default=0)                          # 数学成绩，整数，默认为0
    chinese = db.Column(db.Integer, default=0)                       # 语文成绩，整数，默认为0
    english = db.Column(db.Integer, default=0)                       # 英语成绩，整数，默认为0
    python_web = db.Column(db.Integer, default=0)               # Python_Web成绩，整数，默认为0

