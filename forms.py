from flask_wtf import FlaskForm
from wtforms import StringField, SubmitField, IntegerField, DateField
from wtforms.validators import InputRequired, Email, NumberRange

class MyForm(FlaskForm):
    first_name = StringField('First Name',validators=[InputRequired()])
    last_name  = StringField('Last Name',validators=[InputRequired()])
    email = StringField('Email',validators=[InputRequired(),Email()])
    phone = StringField('Phone',validators=[InputRequired()])
    hire_date = DateField('Hire Date',validators=[InputRequired()])
    job_title = StringField('Job Title',validators=[InputRequired()])
    salary = StringField('Salary',validators=[InputRequired()])
    submit = SubmitField('Submit')
    