from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route('/')
def home():
    return "SUMO Backend is Running!"

@app.route('/set_ambulance_route', methods=['POST'])
def set_route():
    data = request.json
    start = data.get('start')
    end = data.get('end')
    print(f"Received route from {start} to {end}")

    # For now just return dummy response
    return jsonify({
        "status": "ok",
        "message": f"Route set from {start} to {end}",
        "estimated_time": "5 mins"
    })

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
