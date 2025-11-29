from flask import Flask, render_template, request
from ai_helper import generate_study_plan

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/plan', methods=['POST'])
def plan():
    subjects = request.form.get('subjects').split(',')
    subjects = [s.strip() for s in subjects if s.strip()]
    hours_per_day = int(request.form.get('hours'))
    exam_date = request.form.get('exam_date')

    study_plan = generate_study_plan(subjects, hours_per_day, exam_date)
    return render_template('schedule.html', plan=study_plan)

@app.route('/dashboard')
def dashboard():
    # for now,, static placeholder dashboard lol
    return render_template('dashboard.html')

if __name__ == "__main__":
    app.run(debug=True)
