from flask import Flask, request, jsonify

app = Flask(__name__)
data = []

# ISSUE 1: Business logic & validation tightly coupled inside the HTTP route handler
# ISSUE 2: Magic numbers (0, 100, 85, 70, 50) and inconsistent naming (addStud, m, st)
@app.route('/students', methods=['POST'])
def addStud():
    body = request.get_json()
    if not body or 'name' not in body or 'mark' not in body:
        return jsonify({"err": "Invalid input"}), 400
    
    m = body['mark']
    if type(m) not in [int, float] or m < 0 or m > 100:
        return jsonify({"err": "Invalid mark"}), 400

    # Inline grade calculation with hardcoded thresholds
    if m >= 85:
        g = 'A'
    elif m >= 70:
        g = 'B'
    elif m >= 50:
        g = 'C'
    else:
        g = 'F'

    st = {
        "id": len(data) + 1,
        "name": body['name'].strip(),
        "mark": m,
        "grade": g
    }
    data.append(st)
    return jsonify(st), 201