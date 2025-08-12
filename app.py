from flask import Flask, render_template, jsonify
import socket
import datetime
import os

app = Flask(__name__)

@app.route('/')
def home():
    hostname = socket.gethostname()
    current_time = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    return render_template('index.html', hostname=hostname, time=current_time)

@app.route('/health')
def health():
    return jsonify({
        'status': 'healthy',
        'timestamp': datetime.datetime.now().isoformat(),
        'hostname': socket.gethostname()
    })

@app.route('/status')
def status():
    return jsonify({
        'app': 'deploy-test-app',
        'version': '1.0.0',
        'hostname': socket.gethostname(),
        'timestamp': datetime.datetime.now().isoformat(),
        'environment': os.getenv('FLASK_ENV', 'development')
    })

@app.route('/api/info')
def api_info():
    return jsonify({
        'message': 'Hello from your deployed Python app!',
        'deployment_test': 'successful',
        'hostname': socket.gethostname(),
        'current_time': datetime.datetime.now().isoformat()
    })

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=3003, debug=False)
