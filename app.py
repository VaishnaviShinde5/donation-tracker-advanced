from flask import Flask, render_template, request, redirect, jsonify
from blockchain import Blockchain
from datetime import datetime
import time

app = Flask(__name__)
blockchain = Blockchain()

@app.template_filter('format_time')
def format_time_filter(s):
    try:
        return datetime.fromtimestamp(float(s)).strftime("%Y-%m-%d %H:%M:%S")
    except Exception:
        return str(s)

@app.route('/')
def index():
    return render_template('index.html', chain=blockchain.chain, valid=blockchain.is_chain_valid())

@app.route('/donate', methods=['POST'])
def donate():
    name = request.form['name']
    amount = request.form['amount']
    message = request.form['message']

    data = {
        "donor": name,
        "amount": amount,
        "message": message,
        "timestamp": time.time()
    }

    blockchain.add_block(data)
    return redirect('/')

@app.route('/chain', methods=['GET'])
def get_chain():
    chain_data = []
    for block in blockchain.chain:
        chain_data.append({
            "index": block.index,
            "timestamp": block.timestamp,
            "data": block.data,
            "hash": block.hash,
            "previous_hash": block.previous_hash
        })
    return jsonify({
        "length": len(chain_data),
        "valid": blockchain.is_chain_valid(),
        "chain": chain_data
    })

if __name__ == '__main__':
    app.run(debug=True)
