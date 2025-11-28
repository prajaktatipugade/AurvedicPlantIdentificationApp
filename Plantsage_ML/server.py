from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)

# Allow all origins (Development Use Only)
CORS(app)

# OR Allow only specific frontend origins (More Secure)
CORS(app, resources={r"/*": {"origins": ["http://192.168.1.100:5000", "http://localhost:3000"]}})

@app.route('/predict', methods=['POST'])
def predict():
    return jsonify({'message': 'CORS enabled'})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
