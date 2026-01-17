# This line of code is importing various modules and objects from different files and packages.
from flask import render_template, request, redirect, url_for, flash, session
from app import app, db, cipher_suite
from app.models import Password
import re

def validate_password(password):
    if len(password) < 8:
        return False, "Password must be at least 8 characters long"
    
    has_digit = bool(re.search(r'\d', password))
    has_lower = bool(re.search(r'[a-z]', password))
    has_upper = bool(re.search(r'[A-Z]', password))
    
    types_count = sum([has_digit, has_lower, has_upper])
    
    if types_count < 2:
        return False, "Password must contain at least 2 of the following: numbers, lowercase letters, uppercase letters"
    
    return True, "Password is valid"

# `@app.route('/')` is a decorator in Flask that associates the following function with the specified
# URL route. In this case, it associates the `index()` function with the root URL ("/"). So when a
# user visits the root URL of the application, the `index()` function will be executed.
@app.route('/')
def index():
# The code `passwords = Password.query.all()` retrieves all the passwords from the database by
# querying the `Password` model.
    passwords = Password.query.all()
    return render_template('index.html', passwords=passwords)

@app.route('/add_password', methods=['GET', 'POST'])
def add_password():
    if request.method == 'POST':
        name = request.form['name']
        username = request.form['username']
        password = request.form['password']
        
        existing_password = Password.query.filter_by(name=name).first()
        if existing_password:
            session['temp_name'] = name
            session['temp_username'] = username
            flash('Duplicated service name', 'danger')
            return redirect(url_for('add_password'))
        
        is_valid, message = validate_password(password)
        if not is_valid:
            session['temp_name'] = name
            session['temp_username'] = username
            flash(message, 'danger')
            return redirect(url_for('add_password'))
        
        encrypted_password = cipher_suite.encrypt(password.encode()).decode()
        new_password = Password(name=name, username=username, encrypted_password=encrypted_password)
        db.session.add(new_password)
        db.session.commit()
        
        session.pop('temp_name', None)
        session.pop('temp_username', None)
        flash('Password added successfully!', 'success')
        return redirect(url_for('index'))
    
    name = session.pop('temp_name', None)
    username = session.pop('temp_username', None)
    return render_template('add_password.html', name=name, username=username)


@app.route('/view_password/<int:id>')
def view_password(id):
    # This code block is defining a route `/view_password/<int:id>` that handles a GET request. It
    # retrieves a password from the database based on the provided `id` parameter. If a password is found,
    # it decrypts the encrypted password using the `cipher_suite` and renders the `view_password.html`
    # template with the password and decrypted password as variables.
    password = Password.query.get(id)
    if password:
        decrypted_password = cipher_suite.decrypt(password.encrypted_password.encode()).decode()
        return render_template('view_password.html', password=password, decrypted_password=decrypted_password)
    else:
        flash('Password not found', 'danger')
        return redirect(url_for('index'))


@app.route('/edit_password/<int:id>', methods=['GET', 'POST'])
def edit_password(id):
    password = Password.query.get(id)
    if password:
        if request.method == 'POST':
            if 'verify_password' in request.form:
                user_password = request.form['user_password']
                decrypted_old_password = cipher_suite.decrypt(password.encrypted_password.encode()).decode()
                
                if user_password != decrypted_old_password:
                    flash('Incorrect password', 'danger')
                    return redirect(url_for('edit_password', id=id))
                
                name = request.form['name']
                username = request.form['username']
                new_password = request.form['password']
                
                if new_password == decrypted_old_password:
                    session['temp_name'] = name
                    session['temp_username'] = username
                    session['temp_new_password'] = new_password
                    flash('New password cannot be the same as old password', 'danger')
                    return redirect(url_for('edit_password', id=id))
                
                is_valid, message = validate_password(new_password)
                if not is_valid:
                    session['temp_name'] = name
                    session['temp_username'] = username
                    session['temp_new_password'] = new_password
                    flash(message, 'danger')
                    return redirect(url_for('edit_password', id=id))
                
                encrypted_password = cipher_suite.encrypt(new_password.encode()).decode()
                password.name = name
                password.username = username
                password.encrypted_password = encrypted_password
                
                session.pop('temp_name', None)
                session.pop('temp_username', None)
                session.pop('temp_new_password', None)
                db.session.commit()
                flash('Password edited successfully!', 'success')
                return redirect(url_for('index'))
            else:
                name = request.form['name']
                username = request.form['username']
                new_password = request.form['password']
                return render_template('edit_password.html', password=password, name=name, username=username, new_password=new_password, show_verify=True)
        
        name = session.pop('temp_name', None)
        username = session.pop('temp_username', None)
        new_password = session.pop('temp_new_password', None)
        if name or username or new_password:
            return render_template('edit_password.html', password=password, name=name, username=username, new_password=new_password, show_verify=True)
        
        return render_template('edit_password.html', password=password)
    else:
        flash('Password not found', 'danger')
        return redirect(url_for('index'))

@app.route('/edit_password_name/<int:id>', methods=['GET', 'POST'])
def edit_password_name(id):
    # This code block is handling the editing of the name of a password in the database.
    password = Password.query.get(id)
    if password:
        if request.method == 'POST':
            name = request.form['name']
            password.name = name
            db.session.commit()
            flash('Password name edited successfully!', 'success')
            return redirect(url_for('index'))
        return render_template('edit_password_name.html', password=password)
    else:
        flash('Password not found', 'danger')
        return redirect(url_for('index'))

@app.route('/edit_password_username/<int:id>', methods=['GET', 'POST'])
def edit_password_username(id):
    # This code block is handling the editing of the username of a password in the database.
    password = Password.query.get(id)
    if password:
        if request.method == 'POST':
            username = request.form['username']
            password.username = username
            db.session.commit()
            flash('Username edited successfully!', 'success')
            return redirect(url_for('index'))
        return render_template('edit_password_username.html', password=password)
    else:
        flash('Password not found', 'danger')
        return redirect(url_for('index'))    

@app.route('/delete_password/<int:id>', methods=['POST'])
def delete_password(id):
    password = Password.query.get(id)
    if password:
        if 'user_password' in request.form:
            user_password = request.form['user_password']
            decrypted_password = cipher_suite.decrypt(password.encrypted_password.encode()).decode()
            
            if user_password != decrypted_password:
                flash('Incorrect password', 'danger')
                return redirect(url_for('index'))
            
            db.session.delete(password)
            db.session.commit()
            flash('Password deleted successfully!', 'success')
        else:
            flash('Password has not been deleted', 'danger')
    else:
        flash('Password not found', 'danger')
    return redirect(url_for('index'))
