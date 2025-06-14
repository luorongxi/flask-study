# 导入Flask
import secrets

from flask import Flask, session

# 创建Flask应用对象
app = Flask(__name__)

# 设置密钥：secret_key
app.secret_key = secrets.token_hex()

# 将session对象储存到cookie中
@app.route('/set_session/<username>')
def set_session(username):
    session['username'] = username
    return f'Session set for {username}'

# 获取储存到cookie中的session对象数据
@app.route('/get_session')
def get_session():
    username = session.get('username')
    return f'Hello, {username}!' if username else 'No session data'

if __name__ == '__main__':
    # 启动服务
    app.run(debug=True, port=5000, host='0.0.0.0')