from flask import Flask, render_template, request, redirect, url_for
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///guestbook.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

# Model
class GuestbookEntry(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(100))
    message = db.Column(db.Text, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

# Home page - Read
@app.route('/')
def index():
    messages = GuestbookEntry.query.order_by(GuestbookEntry.created_at.desc()).all()
    return render_template('index.html', messages=messages)

# Add new message - Create
@app.route('/add', methods=['GET', 'POST'])
def add_message():
    if request.method == 'POST':
        name = request.form['name']
        email = request.form['email']
        message = request.form['message']
        new_entry = GuestbookEntry(name=name, email=email, message=message)
        db.session.add(new_entry)
        db.session.commit()
        return redirect(url_for('index'))
    return render_template('add_message.html')


@app.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit_message(id):
    entry = GuestbookEntry.query.get_or_404(id)
    if request.method == 'POST':
        entry.name = request.form['name']
        entry.email = request.form['email']
        entry.message = request.form['message']
        db.session.commit()
        return redirect(url_for('index'))
    return render_template('edit_message.html', entry=entry)


@app.route('/delete/<int:id>')
def delete_message(id):
    entry = GuestbookEntry.query.get_or_404(id)
    db.session.delete(entry)
    db.session.commit()
    return redirect(url_for('index'))

if __name__ == '__main__':
    with app.app_context():
        db.create_all()  
    app.run(debug=True)