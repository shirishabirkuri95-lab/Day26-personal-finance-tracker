import json, time, csv
from flask import Flask, request, jsonify
from models import FinanceTracker, Income, Expense

app = Flask(__name__)
tracker = FinanceTracker()

# Load data on startup - 70k records
def load_initial():
    try:
        with open('data/transactions.json') as f:
            data = json.load(f)
        tracker.load_from_dicts(data)
        print(f"Loaded {len(tracker.transactions)} records")
    except FileNotFoundError:
        print("No data file, starting empty")

load_initial()

@app.route('/')
def home():
    return jsonify({"message": "Personal Finance Tracker API - Day 26", "records": len(tracker.transactions)})

@app.route('/transactions', methods=['GET'])
def get_transactions():
    limit = request.args.get('limit', 100, type=int)
    category = request.args.get('category')
    if category:
        result = [t.to_dict() for t in tracker.filter_by_category(category)[:limit]]
    else:
        result = tracker.get_all(limit)
    return jsonify(result)

@app.route('/summary', methods=['GET'])
def get_summary():
    start = time.time()
    s = tracker.summary()
    s['processing_time_seconds'] = round(time.time() - start, 3)
    return jsonify(s)

@app.route('/transactions', methods=['POST'])
def add_transaction():
    # Raw JSON payload handling
    data = request.get_json()
    if not data:
        return jsonify({"error": "JSON body required"}), 400
    # Input checks
    if not data.get('category') or not data.get('amount'):
        return jsonify({"error": "category and amount required"}), 400
    try:
        amount = float(data['amount'])
        if amount <= 0:
            return jsonify({"error": "amount must be > 0"}), 400
    except ValueError:
        return jsonify({"error": "amount must be number"}), 400

    new_id = len(tracker.transactions) + 1
    if data.get('type','expense').lower() == 'income':
        obj = Income(new_id, data.get('date','2026-01-01'), data['category'], amount, data.get('description',''))
    else:
        obj = Expense(new_id, data.get('date','2026-01-01'), data['category'], amount, data.get('description',''))
    tracker.add(obj)
    return jsonify({"message": "Added", "transaction": obj.to_dict()}), 201

if __name__ == '__main__':
    with open('config.json') as f:
        cfg = json.load(f)
    app.run(host=cfg['HOST'], port=cfg['PORT'], debug=True)
