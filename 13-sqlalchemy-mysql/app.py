# 导入Flask
from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import text

# 创建Flask应用对象
app = Flask(__name__)

# 读取配置文件
app.config.from_object('config')

# 创建SQLAlchemy对象
db = SQLAlchemy(app)

# 测试连接
with app.app_context():
    with db.engine.connect() as conn:
        rs = conn.execute(text('select 1'))
        print(rs.fetchone())

if __name__ == '__main__':
    # 启动服务
    app.run(debug=True, port=5000, host='0.0.0.0')