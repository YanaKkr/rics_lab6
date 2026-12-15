import os
from flask import Flask
app = Flask(__name__)

@app.route('/')
def home():
    env_msg = os.environ.get("APP_MESSAGE", "Default message")
    return f"Hello from Flask app on Kubernetes! (v2 - Updated!) | ConfigMap: {env_msg}\n"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
