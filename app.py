import csv
from flask import Flask, render_template, request, redirect, url_for, flash, jsonify
from datetime import datetime
from urllib.parse import quote_plus
import secrets


app = Flask(__name__)
app.secret_key = secrets.token_hex(32)

STUDENTS_CSV = 'students.csv'


def load_student_data():
    students = []
    try:
        with open(STUDENTS_CSV, newline='', encoding='utf-8') as csvfile:
            csvreader = csv.DictReader(csvfile)
            for row in csvreader:
                # normalize whitespace
                row = {k: v.strip() for k, v in row.items()}
                students.append(row)
    except FileNotFoundError:
        print(f"{STUDENTS_CSV} not found")
    return students


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/student_login', methods=['GET', 'POST'])
def student_login():
    if request.method == 'POST':
        reg_no = request.form.get('reg_no', '').strip()
        dob_input = request.form.get('dob', '').strip()

        # handle the HTML date input format
        try:
            dob = datetime.strptime(dob_input, "%Y-%m-%d").strftime("%d-%m-%Y")
        except Exception:
            dob = dob_input  # if user entered text or something else

        students = load_student_data()

        student = next(
            (s for s in students if s.get('reg_no', '') == reg_no and s.get('dob', '') == dob),
            None
        )

        if student:
            return redirect(url_for('student_dashboard', reg_no=reg_no))
        else:
            flash("Invalid Registration Number or Date of Birth!", "error")

    return render_template('student_login.html')


@app.route('/student_dashboard/<reg_no>')
def student_dashboard(reg_no):
    students = load_student_data()
    student = next((s for s in students if s.get('reg_no') == reg_no), None)

    if not student:
        flash("Student not found!", "error")
        return redirect(url_for('student_login'))

    # Build UPI link
    pa = "6369189844@superyes"
    pn = "Abinanthan V"
    tn = "Exam fees"
    am = student.get('fees', '')

    upi_link = (
        f"upi://pay?pa={pa}"
        f"&pn={quote_plus(pn)}"
        f"&am={quote_plus(am)}"
        f"&tn={quote_plus(tn)}&cu=INR"
    )

    return render_template(
        'student_dashboard.html',
        name=student.get('name'),
        reg_no=student.get('reg_no'),
        fees=student.get('fees'),
        upi_link=upi_link
    )


@app.route('/admin_login', methods=['GET', 'POST'])
def admin_login():
    if request.method == 'POST':
        password = request.form.get('password', '')
        if password == '1234':  # only for demo — replace in prod
            return redirect(url_for('admin_dashboard'))
        else:
            flash("Incorrect password!", "error")
    return render_template('admin_login.html')


@app.route('/admin_dashboard')
def admin_dashboard():
    students = load_student_data()
    return render_template('admin_dashboard.html', students=students)






if __name__ == '__main__':
    app.run(debug=True)
