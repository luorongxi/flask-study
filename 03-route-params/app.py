# 导入Flask
from flask import Flask, url_for

# 创建Flask应用对象
app = Flask(__name__)

# 路由route + 视图函数
@app.route('/')
def index():
    return 'Index Page'

@app.route('/hello')
def hello():
    return 'Hello, World'


# 路由参数
# 1. string：（缺省值）接受任何不包含斜杠的文本
@app.route('/string/<string:username>')
#@app.route('/string/<username>')
def get_string(username):
    print(type(username)) # <class 'str'>
    return username

# 2. int：接受正整数
@app.route('/int/<int:id>')
def get_int(id):
    print(type(id)) # <class 'int'>
    return str(id) # 返回值不能是int

# 3. float：接受正浮点型
@app.route('/float/<float:money>')
def get_float(money):
    print(type(money)) # <class 'float'>
    return str(money) # 返回值不能是float


# 4. path：类似 string，但可以包含斜杠
@app.route('/path/<path:name>')
def get_path(name):
    print(type(name)) # <class 'str'>
    return str(name)

# 5. uuid：接受uuid字符串（唯一，一种生成规则）
@app.route('/getuuid')
def uuid():
    import uuid
    return str(uuid.uuid4())
@app.route('/uuid/<uuid:id>')
def get_uuid(id):
    print(type(id)) # <class 'uuid.UUID'>
    return str(id)

# 6. any：从列出的选项中选择一个
@app.route('/any/<any(apple, orange, banana):fruit>')
def get_any(fruit):
    print(type(fruit)) # <class 'str'>
    return str(fruit)

@app.route('/projects/')
def projects():
    return 'The project page'

@app.route('/about')
def about():
    return 'The about page'

@app.route('/test')
def test():
    print(url_for('index'))
    print(url_for('hello'))
    print(url_for('hello', next='/'))
    print(url_for('get_string', username='John Doe'))
    return 'test'

if __name__ == '__main__':
    # 启动服务
    app.run(debug=True, port=5000, host='0.0.0.0')