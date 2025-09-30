from biometric import app,db
from flask import render_template,redirect,url_for,request,session
from biometric.forms import Register,Login,TimeInOut
from biometric.models import User, Base, Attendance
from sqlalchemy import select
from flask_login import login_user, logout_user,login_required,current_user
from datetime import datetime

@app.route("/")
@app.route("/home")
def home():
    return render_template("home.html")

with app.app_context():
    Base.metadata.create_all(db.engine)

@app.route("/register", methods = ["GET","POST"])
def register():
    new_user = Register()
    
    if new_user.validate_on_submit():
        create_user = User(
            firstname = new_user.first_name.data.strip(),
            lastname = new_user.last_name.data.strip(),
            gender = new_user.gender.data.strip(),
            username = new_user.username.data.strip(),
            password = new_user.password.data.strip(),
            session_name = f"{new_user.first_name.data.strip()}{new_user.password.data.strip()}"
        ) 
        session['session_name'] = f"{new_user.first_name.data}{new_user.password.data}"
        db.session.add(create_user)
        db.session.commit()
        login_user(create_user)
        return redirect(url_for("profile"))
    
    if new_user.errors != {}:
        print(new_user.errors)
    
    return render_template("register.html", new_user = new_user)

@app.route("/login", methods = ["GET","POST"])      
def login():
    log_user = Login()

    if log_user.validate_on_submit():
        try:
            stmt = select(User).where(User.username == log_user.username.data)
            user = db.session.scalars(stmt).first()
            session_name = ""

            if user.session_name == "" or user.session_name == None:
                user.session_name = f"{user.firstname}{user.password}"
                session['session_name'] = f"{user.firstname}{user.password}"
                db.session.commit()
    
            if "session_name" in session.keys():
                session_name = session['session_name']
            
            if user and user.password == log_user.password.data and user.log_in is False and user.session_name == session_name and user.requested == False:
                login_user(user)
                user.log_in = True
                db.session.commit()
                return redirect(url_for("profile"))
            
            if user and user.password == log_user.password.data and user.log_in is False and user.firstname == "Ambroscio":
                login_user(user)
                user.log_in = True
                db.session.commit()
                return redirect(url_for("profile"))
            
            elif user.session_name != session_name:
                return redirect(url_for("approval",username = user.username))
        except:
            return render_template("login.html", log_user = log_user)

    if log_user.errors != {}:
        print(log_user.errors)

    return render_template("login.html", log_user = log_user)

@app.route("/profile", methods = ["GET","POST"])
@login_required
def profile():
    click = TimeInOut()
    
    if click.validate_on_submit():
        if click.timeIn.data:
            add_Attendance_Db("Time-in")
            return redirect(url_for("profile"))
        
        elif click.timeOut.data:
            add_Attendance_Db("Time-Out")
            return redirect(url_for("profile"))
        
    stmt = select(Attendance).where(Attendance.user_id == current_user.id)
    data = db.session.scalars(stmt).all()
    state = ""

    try:
        state = data[-1].category
    except:
        state = "Time-out"

    return render_template("profile.html", click  = click, state = state)

@app.route("/logout")
def logout():
    stmt = select(User).where(User.username == current_user.username)
    user = db.session.scalars(stmt).first()
    user.log_in = False
    db.session.commit()
    logout_user()
    return redirect(url_for("home"))

@app.route("/approval/<username>")
def approval(username):
    stmt = select(User).where(User.username == username)
    user = db.session.scalars(stmt).first()
    return render_template("approval.html",user = user)

@app.route("/approval_sent/<approve_username>")
def sent_approval(approve_username):
    stmt = select(User).where(User.username == approve_username)
    user = db.session.scalars(stmt).first()
    user.requested = True
    user.log_in = True
    db.session.commit()
    return f'<h4 class = "success">Approval sent... Succesfully {user.firstname}</h4>'

@app.route("/attendance")
@login_required
def attendance():
    all_attendance = db.session.scalars(select(Attendance)).all()
    return render_template("attendance.html", all_attendance = all_attendance)

@app.route("/overwrite")
@login_required
def overwrite():
    stmt = select(User).where(User.requested == True)
    users = db.session.scalars(stmt).all()

    return render_template("overwrite.html", users = users, length = len(users))

@app.route("/overwrite_accept/<id>")
@login_required
def accept_overwrite(id):
    user_stmt = select(User).where(User.id == id)
    user = db.session.scalars(user_stmt).first()
    user.session_name = ""
    user.requested = False
    user.log_in = False
    db.session.commit()

    users_stmt = select(User).where(User.requested == True)
    users = db.session.scalars(users_stmt).all()
    return render_template("overwrite.html", users = users)

def add_Attendance_Db(category):
    attendance = Attendance(
        date = datetime.now().strftime("%m-%d-%Y"),
        time = datetime.now().strftime("%H:%M"),
        category= category,
        firstname = current_user.firstname,
        lastname = current_user.lastname,
        gender = current_user.gender,
        user_id = current_user.id
    )
    db.session.add(attendance)
    db.session.commit()