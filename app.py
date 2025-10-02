from flask import Flask,render_template,request,redirect,url_for
from forms import MyForm
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.secret_key = 'supersecretkey'

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///test_db.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

class User(db.Model):
      emp_id = db.Column(db.Integer, primary_key=True)
      first_name = db.Column(db.String(120))
      last_name = db.Column(db.String(120))
      email = db.Column(db.String(120),nullable = False, unique = True)
      phone = db.Column(db.String(120),nullable = False, unique = True)
      hire_date = db.Column(db.Date, nullable=False)
      job_title = db.Column(db.String(120),nullable = False)
      salary = db.Column(db.Integer)

      
@app.route('/')
def dashboard():         
    all_users = User.query.all()
    return render_template("dashboard.html", users= all_users)

@app.route('/form',methods = ['GET','POST'])
def forms():
    form = MyForm()
    if request.method == 'POST' and form.validate_on_submit():
        first_name = form.first_name.data
        last_name = form.last_name.data
        email = form.email.data
        phone = form.phone.data
        hire_date = form.hire_date.data
        job_title = form.job_title.data
        salary = form.salary.data

        new_user = User(first_name = first_name,last_name = last_name, email = email, phone = phone, hire_date = hire_date, job_title = job_title, salary = salary)
        db.session.add(new_user)
        db.session.commit()
        return redirect(url_for('dashboard'))
    
    return render_template("forms.html", form=form)


@app.route('/delete_user/<int:emp_id>', methods = ['POST'])
def delete_user(emp_id):
    user = User.query.get(emp_id)
    if user:
        db.session.delete(user)
        db.session.commit()
    return redirect(url_for('dashboard'))

@app.route('/update', methods=['GET', 'POST'])
def update():
    if request.method == 'POST':
        user_id = request.form.get('user_id')
        new_first_name = request.form.get('new_first_name')
        new_last_name = request.form.get('new_last_name')
        new_email = request.form.get('new_email')
        new_phone_number = request.form.get('new_phone')
        new_job_title = request.form.get('new_job_title')
        new_salary = request.form.get('new_salary')

        user_to_update = User.query.get(user_id)
        if user_to_update:
            user_to_update.first_name = new_first_name
            user_to_update.last_name = new_last_name
            user_to_update.email = new_email
            user_to_update.phone = new_phone_number
            user_to_update.job_title = new_job_title
            user_to_update.salary = new_salary
            
            db.session.commit()
        return redirect(url_for('dashboard'))
    
    all_users = User.query.all()
    return render_template('update.html', users=all_users)

if __name__  == '__main__':
     app.run(debug=True)