# 导入Flask
from flask import Flask, render_template, request, flash, url_for
from werkzeug.utils import redirect

# 创建Flask应用对象
app = Flask(__name__)

# 设置密钥：secret_key
app.secret_key = 'flyoss'

# 路由route + 视图函数
@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        username = request.form.get('username')
        if not username:
            flash('用户名不能为空', 'error')
        else:
            flash(f'欢迎你， {username}', 'success')
        return redirect(url_for('result'))
    return render_template('index.html')

@app.route('/result')
def result():
    return render_template('result.html')

if __name__ == '__main__':
    # 启动服务
    app.run(debug=True, port=5000, host='0.0.0.0')