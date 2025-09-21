# ✅ app.py (Flask Web Server)
from flask import Flask, render_template, request, jsonify, redirect, url_for, session
from chatbot import get_bot_response, add_question_answer

app = Flask(__name__)
app.secret_key = "secret123"

# Dummy admin credentials
ADMIN_USERNAME = "admin"
ADMIN_PASSWORD = "1234"

@app.route('/')
def index():
    return render_template('index.html')  # ✅ Public chatbot page

@app.route('/get_response', methods=['POST'])
def get_response():
    user_msg = request.json.get('message')
    bot_reply = get_bot_response(user_msg)
    return jsonify({'response': bot_reply})

@app.route('/admin-login', methods=['GET', 'POST'])
def admin_login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        if username == ADMIN_USERNAME and password == ADMIN_PASSWORD:
            session['admin'] = True
            return redirect('/admin')
        else:
            return render_template('login.html', error="Invalid credentials")
    return render_template('login.html')

@app.route('/admin')
def admin():
    if not session.get('admin'):
        return redirect(url_for('admin_login'))
    return render_template('admin.html')

@app.route('/add_qa', methods=['POST'])
def add_qa():
    if not session.get('admin'):
        return jsonify({"status": "error", "message": "Unauthorized access"})
    data = request.json
    question = data.get('question', '').strip()
    answer = data.get('answer', '').strip()
    success = add_question_answer(question, answer)
    if success:
        return jsonify({"status": "success", "message": "✅ Q&A added!"})
    return jsonify({"status": "error", "message": "❌ Fields required."})

@app.route('/logout')
def logout():
    session.pop('admin', None)
    return redirect('/')

if __name__ == '__main__':
    app.run(debug=True)
