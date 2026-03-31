from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

@app.route('/login', methods=['POST'])
def login():
    data = request.get_json()
    print(data)

    username = data.get("username")
    password = data.get("password")

    if username == "devi" and  password == "1234" :
        return jsonify({"message":"Login successful"})
    else:
        return jsonify({"message":"Invalid credentials"})

app.run(debug=True)
