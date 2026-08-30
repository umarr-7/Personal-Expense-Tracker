import csv
import os
from datetime import datetime
from flask import Flask, request, jsonify
from flask_cors import CORS  # To allow browser requests

app = Flask(__name__)
CORS(app)  # Enable cross-origin requests (for local development)

FILENAME = 'expenses.csv'
FIELDNAMES = ['date', 'category', 'amount', 'description']

def add_expense(date, category, amount, description):
    try:
        file_exists = os.path.isfile(FILENAME)
        with open(FILENAME, 'a', newline='') as file:
            writer = csv.DictWriter(file, fieldnames=FIELDNAMES)
            if not file_exists:
                writer.writeheader()
            writer.writerow({
                'date': date,
                'category': category,
                'amount': amount,
                'description': description
            })
        return True, "Expense added successfully."
    except Exception as e:
        return False, f"Error adding expense: {e}"

def get_all_expenses():
    expenses = []
    try:
        if os.path.isfile(FILENAME):
            with open(FILENAME, 'r') as file:
                reader = csv.DictReader(file)
                for row in reader:
                    expenses.append(row)
    except Exception as e:
        pass  # No file or error, return empty
    return expenses

def get_summary():
    totals = {}
    try:
        if os.path.isfile(FILENAME):
            with open(FILENAME, 'r') as file:
                reader = csv.DictReader(file)
                for row in reader:
                    cat = row['category']
                    amt = float(row['amount'])
                    totals[cat] = totals.get(cat, 0) + amt
    except Exception:
        pass  # No file or error, return empty
    return totals

@app.route('/add', methods=['POST'])
def api_add_expense():
    data = request.json
    date = data.get('date', datetime.today().strftime('%Y-%m-%d'))
    category = data.get('category')
    amount = data.get('amount')
    description = data.get('description', '')
    
    if not category or not amount:
        return jsonify({'error': 'Category and amount are required'}), 400
    
    success, message = add_expense(date, category, str(amount), description)
    return jsonify({'success': success, 'message': message})

@app.route('/expenses', methods=['GET'])
def api_view_expenses():
    expenses = []
    try:
        with open(FILENAME, 'r') as file:
            reader = csv.DictReader(file)
            for row in reader:
                cleaned_row = {
                    'date': row.get('date') or '',
                    'category': row.get('category') or '',
                    'amount': float(row.get('amount') or 0),
                    'description': row.get('description') or ''
                }
                expenses.append(cleaned_row)
    except (FileNotFoundError, ValueError) as e:
        print(f"Error reading expenses: {e}")
        return jsonify({"error": "Failed to load expenses"}), 500
    return jsonify(expenses)

@app.route('/summary', methods=['GET'])
def api_summary():
    totals = get_summary()
    return jsonify(totals)

@app.route('/total', methods=['GET'])
def api_total_expenses():
    total = 0.0
    try:
        with open(FILENAME, 'r') as file:
            reader = csv.DictReader(file)
            for row in reader:
                amount = row.get('amount')
                if amount:
                    try:
                        total += float(amount)
                    except ValueError:
                        pass  # Skip invalid amounts
    except FileNotFoundError:
        pass  # No file, total remains 0
    return jsonify({"total_expenses": total})


@app.route('/clear', methods=['POST'])
def api_clear_data():
    if os.path.exists(FILENAME):
        os.remove(FILENAME)
    return jsonify({'message': 'All data cleared.'})

if __name__ == '__main__':
    # Optional: Keep a simple console mode if you want
    print("Starting web server on http://localhost:5000")
    print("Access the API at: /add (POST), /expenses (GET), /summary (GET), /clear (POST)")
    app.run(debug=True, port=5000)
