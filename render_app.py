from flask import Flask, request, jsonify
from binance.client import Client
import os

app = Flask(__name__)

BINANCE_API_KEY = os.getenv("BINANCE_API_KEY")
BINANCE_SECRET_KEY = os.getenv("BINANCE_SECRET_KEY")

client = Client(BINANCE_API_KEY, BINANCE_SECRET_KEY)

@app.route("/health", methods=["GET"])
def health():
    return jsonify({"status": "running"}), 200

@app.route("/trade", methods=["POST"])
def trade():
    try:
        data = request.get_json()
        symbol = data.get("symbol", "BTCUSDT")
        side = data.get("side", "BUY")
        quantity = float(data.get("quantity", 0.001))

        order = client.create_order(
            symbol=symbol,
            side=side,
            type="MARKET",
            quantity=quantity
        )
        return jsonify(order)
    except Exception as e:
        return jsonify({"error": str(e)}), 400

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
