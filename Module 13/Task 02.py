from flask import Flask, jsonify, abort

app = Flask(__name__)

airport_db = {
    "EFHK": {
        "Name": "Helsinki Vantaa Airport",
        "Municipality": "Helsinki"
    },
}

@app.route("/kenttä/<icao_code>", methods=["GET"])
def get_airport(icao_code):
    icao = icao_code.upper()
    if icao not in airport_db:
        abort(404, description=f"Airport code {icao} not found")
    info = airport_db[icao]
    response = {
        "ICAO": icao,
        "Name": info["Name"],
        "Municipality": info["Municipality"]
    }
    return jsonify(response)

if __name__ == "__main__":
    print("Starting server... e.g. http://127.0.0.1:3000/kenttä/EFHK")
    app.run(host="127.0.0.1", port=3000, debug=True)
