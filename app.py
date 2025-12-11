from flask import Flask

app = Flask(__name__)

@app.route('/')
def hello_world():
    return 'Hello from backend side!'

@app.route('/api/status')
def get_status():
    return {'status': 'ok', 'service': 'python-flask-backend'}

if __name__ == '__main__':
    app.run(debug=True)