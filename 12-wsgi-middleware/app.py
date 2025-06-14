# 导入Flask
import time

from flask import Flask
from werkzeug import Request


class LoggingMiddleware:

    def __init__(self, app):
        self.app = app

    def __call__(self, environ, start_response):
        # 记录请求开始时间
        start_time = time.time()

        # 使用 Werkzeug 的 Request 解析请求信息
        request = Request(environ)

        # 在请求到达应用之前打印请求信息
        print(f'Request received：{request.method} {request.url}' )

        # 定义 custom_start_response 函数，在响应返回客户端之前计算并打印响应的状态码和处理时间
        def custom_start_response(status, headers, exc_info=None):
            # 记录请求结束时间
            end_time = time.time()
            # 计算处理时间
            duration = end_time - start_time

            # 打印响应状态码和处理时间
            print(f'Response status：{status}, Duration：{duration:.4f}s')

            # 调用原始的 start_response 函数
            return start_response(status, headers, exc_info)

        # 调用原始的应用，并传递 environ 和 custom_start_response
        return self.app(environ, custom_start_response)

# 创建Flask应用对象
app = Flask(__name__)

# 使用 app.wsgi_app 包装中间件
app.wsgi_app = LoggingMiddleware(app.wsgi_app)

# 路由route + 视图函数
@app.route('/')
def hello_world():
    # 响应：返回给浏览器的数据
    return 'Hello World!'

if __name__ == '__main__':
    # 启动服务
    app.run(debug=True, port=5000, host='0.0.0.0')