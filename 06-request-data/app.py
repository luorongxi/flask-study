# 导入Flask
from flask import Flask, request, render_template

# 创建Flask应用对象
app = Flask(__name__)

# 路由route + 视图函数
@app.route('/')
def start_params():
    # 响应：返回给浏览器的数据
    return 'Flask Start Params!'

# url无参
@app.route('/list')
def list():
    return '列表'

# url变量参数
@app.route('/detail/<int:id>')
def detail(id):
    return f'id={id}的详细页面'


# url带参数请求
@app.route('/list/page')
def list_page():
    '''
    http://127.0.0.1:5000/list/page?pageNum=2&pageSize=10
    :return:
    '''
    pageNum = request.args.get('pageNum', default=1, type=int)
    pageSize = request.args.get('pageSize', default=10, type=int)
    print('pageNum:', pageNum, 'pageSize:', pageSize)
    return f'分页列表，当前页：{pageNum}， 每页记录数：{pageSize}'

# 用户登录
@app.route('/login', methods=['GET', 'POST'])
def login():
    print(request.method)
    if request.method == 'GET':
        return render_template('login.html')
    else:
        userName = request.values.get('userName')
        password = request.values.get('password')
        print('userName:', userName, 'password:', password)
        return 'success'

if __name__ == '__main__':
    # 启动服务
    app.run(debug=True, port=5000, host='0.0.0.0')