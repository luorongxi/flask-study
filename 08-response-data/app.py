# 导入Flask
import json

from flask import Flask, render_template, jsonify, make_response

# 创建Flask应用对象
app = Flask(__name__)

# 响应字符串
@app.route('/string')
def response_string():
    # 响应：返回给浏览器的数据
    return 'Response String!'

# 响应HTML
@app.route('/html/<name>')
def response_html(name):
    return render_template('test.html', name=name)

# 响应JSON
@app.route('/jsonify')
def response_jsonify():
    # 字典数据
    data = {
        'name':'flyoss',
        'age': '30'
    }
    return jsonify(data)

# 使用 make_response() 函数自定义响应对象
@app.route('/json')
def response_json():
    data = {
        'name':'flyoss',
        'age': '30'
    }
    response = make_response(json.dumps(data))
    response.mimetype = 'application/json'
    return response

if __name__ == '__main__':
    # 启动服务
    app.run(debug=True, port=5000, host='0.0.0.0')