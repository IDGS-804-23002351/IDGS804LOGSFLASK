from flask import Flask, Blueprint, render_template, redirect, url_for, request, flash
from werkzeug.security import generate_password_hash, check_password_hash

from flask_security import login_required
from flask_security.utils import login_user, logout_user

from .models import User
from . import db, user_datastore
from flask import current_app

auth = Blueprint('auth', __name__, url_prefix='/security', template_folder='templates')

@auth.route('/login')
def login():
    return render_template('security/login.html')

@auth.route('/login', methods=['POST'])
def login_post():
    email = request.form.get('email')
    password = request.form.get('password')
    remember = True if request.form.get('remember') else False

    user = User.query.filter_by(email=email).first()

    if not user or not check_password_hash(user.password, password):
        current_app.logger.warning(f'Intento de acceso fallido para el correo: {email}')
        flash('el email y/o la contraseña son incorrectos.')
        return redirect(url_for('auth.login'))

    login_user(user, remember=remember)
    current_app.logger.info(f'Usuario logueado con exito: ID {user.id} - {user.email}')
    return redirect(url_for('main.profile'))
@auth.route('/register')
def register():
    return render_template('security/register.html')
@auth.route('/register', methods=['POST'])
def register_post():
    name = request.form.get('name')
    email = request.form.get('email')
    password = request.form.get('password')

    user = User.query.filter_by(email=email).first()

    if user:
        flash('Ese correo electrónico ya existe.')
        return redirect(url_for('auth.register'))

    user_datastore.create_user(name=name, email=email, password=generate_password_hash(password, method='pbkdf2:sha256'))
    db.session.commit()
    current_app.logger.info(f'Nuevo usuario registrado: {email}')
    return redirect(url_for('auth.login'))
@auth.route('/logout')
def logout():
    logout_user()
    return redirect(url_for('auth.login'))