from flask import flask ,render_template
app = flask (__name__)
@app.route
def home():
    return render_template('index.html')
@app.route('/student')
def student():
    return render_template('student.html')
@app.route ('/teacher')
def teacher():
    return render_template('teacher,html')
@app.route('parent')
def parent()
    return render_template('parent, html')
@app.route('/admin')
def admin():
    return render_template('admin,html')
if __name__=='__main__':
    app.run(debug=true)
