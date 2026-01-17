# This line of code is importing various modules and objects from different files and packages.
from flask import render_template, request, redirect, url_for, flash
from app import app, db, cipher_suite
from app.models import Password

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
    existing_names = [p.name for p in Password.query.all()]
    
# This code block is handling the addition of a new password to the database.
    if request.method == 'POST':
        name = request.form['name']
        username = request.form['username']
        password = request.form['password']
        
        # Check for duplicate service name
        if name in existing_names:
            flash('Duplicated service name', 'danger')
            return render_template('add_password.html', existing_names=existing_names)
        
        # Validate password
        if len(password) < 8:
            flash('Password must be at least 8 characters long', 'danger')
            return render_template('add_password.html', existing_names=existing_names)
        
        has_upper = any(c.isupper() for c in password)
        has_lower = any(c.islower() for c in password)
        has_digit = any(c.isdigit() for c in password)
        
        if sum([has_upper, has_lower, has_digit]) < 2:
            flash('Password must contain at least two of the following: uppercase letters, lowercase letters, numbers', 'danger')
            return render_template('add_password.html', existing_names=existing_names)

        # The line `encrypted_password = cipher_suite.encrypt(password.encode()).decode()` is encrypting the
        # password using a cipher suite.
        encrypted_password = cipher_suite.encrypt(password.encode()).decode()

        # The code is creating a new instance of the `Password` model with the provided `name`, `username`,
        # and `encrypted_password` values.
        new_password = Password(name=name, username=username, encrypted_password=encrypted_password)
        db.session.add(new_password)
        db.session.commit()

        # This code is handling the addition of a new password to the database.
        flash('Password added successfully!', 'success')
        return redirect(url_for('index'))
    return render_template('add_password.html', existing_names=existing_names)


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
# The code `password = Password.query.get(id)` is retrieving a password from the database based on the
# provided `id` parameter.
    password = Password.query.get(id)
    existing_names = [p.name for p in Password.query.all()]
    
    if password:
        old_password = cipher_suite.decrypt(password.encrypted_password.encode()).decode()
        
        # This code block is handling the editing of a password in the database.
        if request.method == 'POST':
            name = request.form['name']
            username = request.form['username']
            new_password = request.form['password']
            current_password = request.form['current_password']
            
            # Verify current password
            if current_password != old_password:
                flash('Incorrect password', 'danger')
                return render_template('edit_password.html', password=password, existing_names=existing_names, old_password=old_password)
            
            # Check for duplicate service name (excluding current password)
            if name in existing_names and name != password.name:
                flash('Duplicated service name', 'danger')
                return render_template('edit_password.html', password=password, existing_names=existing_names, old_password=old_password)
            
            # Check if new password is same as old password
            if new_password == old_password:
                flash('New password must be different from the old password', 'danger')
                return render_template('edit_password.html', password=password, existing_names=existing_names, old_password=old_password)
            
            # Validate password
            if len(new_password) < 8:
                flash('Password must be at least 8 characters long', 'danger')
                return render_template('edit_password.html', password=password, existing_names=existing_names, old_password=old_password)
            
            has_upper = any(c.isupper() for c in new_password)
            has_lower = any(c.islower() for c in new_password)
            has_digit = any(c.isdigit() for c in new_password)
            
            if sum([has_upper, has_lower, has_digit]) < 2:
                flash('Password must contain at least two of the following: uppercase letters, lowercase letters, numbers', 'danger')
                return render_template('edit_password.html', password=password, existing_names=existing_names, old_password=old_password)
            
            encrypted_password = cipher_suite.encrypt(new_password.encode()).decode()
            password.name = name
            password.username = username
            password.encrypted_password = encrypted_password

            db.session.commit()
            flash('Password edited successfully!', 'success')
            return redirect(url_for('index'))
        
        return render_template('edit_password.html', password=password, existing_names=existing_names, old_password=old_password)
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
    # This code block is handling the deletion of a password from the database.
    password = Password.query.get(id)
    if password:
        if request.form['confirm'] == 'yes':
            current_password = request.form['current_password']
            old_password = cipher_suite.decrypt(password.encrypted_password.encode()).decode()
            
            # Verify current password
            if current_password != old_password:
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
