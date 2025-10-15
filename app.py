from flask import Flask, render_template, redirect, url_for, request, session
from questions import questions

app = Flask(__name__)
app.secret_key = "your_secret_key"  # needed for session management

@app.route('/')
def start():
    session['current_question'] = 0
    session['score'] = 0
    session['questions'] = questions.copy()
    return render_template('start.html')

@app.route('/quiz', methods=['GET', 'POST'])
def quiz():
    if 'current_question' not in session:
        return redirect(url_for('start'))

    if request.method == 'POST':
        selected_option = request.form.get('option')
        correct_answer = session['questions'][session['current_question']]['answer']
        if selected_option == correct_answer:
            session['score'] += 1
        session['current_question'] += 1

        if session['current_question'] >= len(session['questions']):
            return redirect(url_for('end'))

    question_data = session['questions'][session['current_question']]
    return render_template('quiz.html', question=question_data, question_number=session['current_question']+1, total_questions=len(session['questions']))

@app.route('/end')
def end():
    score = session.get('score', 0)
    total = len(session.get('questions', []))
    return render_template('end.html', score=score, total=total)

@app.route('/retry')
def retry():
    return redirect(url_for('start'))

if __name__ == '__main__':
    app.run(debug=True)
