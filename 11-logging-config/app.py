# 导入Flask
import logging
from logging.handlers import RotatingFileHandler

from flask import Flask

# 创建Flask应用对象
app = Flask(__name__)

# 创建日志处理器
file_handler = RotatingFileHandler('app.log', maxBytes=1024 * 1025 * 5, backupCount=2)
console_handler = logging.StreamHandler()

# 设置日记级别
file_handler.setLevel(logging.ERROR)
console_handler.setLevel(logging.DEBUG)

# 定义日志格式
formatter = logging.Formatter(
    '%(asctime)s - %(levelname)s - %(filename)s:%(lineno)d - %(message)s'
)
file_handler.setFormatter(formatter)
console_handler.setFormatter(formatter)

# 将处理器添加到应用的日志记录器
app.logger.addHandler(file_handler)
app.logger.addHandler(console_handler)

# 路由处理函数中添加日志记录
@app.route('/')
def index():
    app.logger.debug('Handling request to the root URL.')
    return 'Hello, World!'

@app.route('/info')
def info():
    app.logger.info('Handling request to the /info URL.')
    return 'Info Page'

@app.route('/warning')
def warning():
    app.logger.warning('Handling request to the /warning URL.')
    return 'Warning Page'

@app.route('/error')
def error():
    try:
        raise Exception("An example exception")
    except Exception as e:
        app.logger.error(f"Exception occurred: {e}", exc_info=True)
        return "Error occurred", 500

if __name__ == '__main__':
    # 启动服务
    app.run(debug=True, port=5000, host='0.0.0.0')