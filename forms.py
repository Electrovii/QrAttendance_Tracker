from flask_wtf import FlaskForm
from wtforms import StringField, SubmitField
from wtforms.validators import DataRequired, Length, Regexp

class SessionForm(FlaskForm):
    """Form for creating a new session"""
    session_name = StringField('Session Name', 
                               validators=[DataRequired(), 
                                           Length(min=3, max=100, 
                                                 message="Session name must be between 3 and 100 characters")])
    submit = SubmitField('Generate QR Code')

class AttendanceForm(FlaskForm):
    """Form for students to mark attendance"""
    student_id = StringField('Student ID', 
                            validators=[DataRequired(), 
                                       Regexp('^\d+$', message="Student ID must contain only numbers"),
                                       Length(min=3, max=20, 
                                             message="Student ID must be between 3 and 20 characters")])
    reg_number = StringField('Registration Number', 
                           validators=[DataRequired(), 
                                      Length(min=3, max=30, 
                                            message="Registration number must be between 3 and 30 characters")])
    name = StringField('Full Name', 
                      validators=[DataRequired(), 
                                 Length(min=3, max=100, 
                                       message="Name must be between 3 and 100 characters")])
    submit = SubmitField('Mark Attendance')
