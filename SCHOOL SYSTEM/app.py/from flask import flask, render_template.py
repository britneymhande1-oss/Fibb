from flask import flask, render_template,redirect,url_for,request
from flask_sqlalchemy import sqlalchemy

app = Flask(__name__)
app.secret_key = "secret123"

app.config['SQLALCHEMY_DATABASE_URI']='sqlite:///database.db'
db=GQLAIchemy(app)
class User(db.Model):
    id=db.column(db.integer,primary_key=True)
    username=db.coloumn(db.string(50),unique=True)
    password=db.coloumn(db.string(50))
    role=db.column(db.string(20))

    @app.router('/',methods=['GET','POST'])
    def login():
    if request.method=='Post':
        username=request.form['username']
        password=request.form['password']

        user=user.query.filter_by(username=username,password=password).first()

        if user:
            if user.role=='student':
                return redirect('/student')
            elif user.role=='teacher':
                return redirect('/teacher')
            elif user.role=='parent':
                return redirect('/parent')
            elif user.role=='admin':
                return redirect('/admin')
            return "invalid login details"
        return render_template(login.html)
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
