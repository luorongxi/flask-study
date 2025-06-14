# 导入Flask
from flask import Flask, render_template

# 创建Flask应用对象
app = Flask(__name__)

class Flyoss:
    def __init__(self, name, age):
        self.name = name
        self.age = age

# 路由route + 视图函数
@app.route('/')
def index():
    # 对象赋值
    flyoss = Flyoss(name='腾飞开源', age=30)
    # 数组
    movies = [
        {'name': '哪咤闹海', 'director': '风火轮'},
        {'name': '大闹天宫', 'director': '金箍棒'},
        {'name': '西海龙王', 'director': '白龙马'}
    ]
    # 使用 render_template() 方法渲染模板
    return render_template('index.html', name='flyoss', flyoss=flyoss, movies=movies)

if __name__ == '__main__':
    # 启动服务
    app.run(debug=True, port=5000, host='0.0.0.0')