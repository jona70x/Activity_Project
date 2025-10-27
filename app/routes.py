from flask import render_template
from .forms import LoginForm
from app import myapp_obj

@myapp_obj.route('/')
# view functions
def home():
    users = {'username' : 'Jonathan'}
    return  render_template("home.html", users=users)

@myapp_obj.route('/dashboard')
def show_dashboard():
    return render_template("dashboard.html")

@myapp_obj.route('/listings')
def show_listings():
    return render_template("listings.html")

@myapp_obj.route('/login')
def login():
    form = LoginForm()
    abc = {'name':'carlos'}
    return render_template('login.html', users=abc, form=form)

@myapp_obj.route('/details')
def listings_details():
    return render_template('details.html')