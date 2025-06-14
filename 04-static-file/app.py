# 导入Flask
from flask import Flask, render_template

# 创建Flask应用对象
app = Flask(__name__)

# 路由route + 视图函数
@app.route('/')
def index():
    # 使用 render_template() 方法渲染模板
    return render_template('index.html', name='flyoss')

if __name__ == '__main__':
    # 启动服务
    app.run(debug=True, port=5000, host='0.0.0.0')