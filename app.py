from flask import Flask, jsonify


app = Flask(__name__)

@app.route('/health', methods=['GET'])
def health_check():
    return jsonify({'service': 'warehouse-status', 'status': 'ready'}), 200