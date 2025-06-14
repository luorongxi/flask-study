# 导入Flask
from flask import Flask, redirect, url_for, abort

# 创建Flask应用对象
app = Flask(__name__)

# 路由route + 视图函数
@app.route('/')
def hello_world():
    # 响应：返回给浏览器的数据
    return 'Hello World!'

# 重定向外部网页地址
@app.route('/redirect')
def do_redirect():
    return redirect('https://www.baidu.com')

# 重定向到内部地址
@app.route('/redirect/to')
def redirect_to_hello_world():
    return redirect(url_for('hello_world'))

@app.route('/abort/<int:id>')
def test_abort(id):
    if id != 1:
        abort(404) # 返回 404 Not Found
    return f'传入值正确：id={id}'

# 自定义错误处理
@app.errorhandler(404)
def not_found(error):
    return "This resource was not found.", 404

if __name__ == '__main__':
    # 启动服务
    app.run(debug=True, port=5000, host='0.0.0.0')