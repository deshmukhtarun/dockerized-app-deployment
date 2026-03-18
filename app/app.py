from flask import Flask
import os
import socket

app = Flask(__name__)
request_count = 0

@app.route('/')
def home():
    global request_count
    request_count += 1
    hostname = socket.gethostname()
    return f'''
    <!DOCTYPE html>
    <html>
    <head>
        <title>Docker App - Tarun Deshmukh</title>
        <meta charset="UTF-8">
        <style>
            body {{ font-family: Arial, sans-serif; margin: 40px; background: #1a1a2e; color: #eee; }}
            h1 {{ color: #00d4ff; }}
            .info {{ background: #16213e; padding: 20px; border-radius: 8px; margin: 20px 0; }}
            .status {{ color: #00ff88; font-weight: bold; }}
        </style>
    </head>
    <body>
        <h1>Dockerized Flask App</h1>
        <div class="info">
            <p class="status">Status: Running inside Docker</p>
            <p>Container Hostname: {hostname}</p>
            <p>Environment: {os.environ.get("APP_ENV", "development")}</p>
            <p>Requests served: {request_count}</p>
            <p>Deployed by: Tarun Deshmukh</p>
        </div>
    </body>
    </html>
    '''

@app.route('/health')
def health():
    return {{"status": "healthy", "requests": request_count}}

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=False)
