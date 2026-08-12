from flask import Flask, render_template
from sqlalchemy import SQLAlchemy
from datetime import datetime

app = Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///data.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)


class user(db.model):
    srno = db.column(db.integer, primary_key=True)
    title = db.column(db.String(100), nullable=False)
    desc = db.column(db.String(500), nullable=False)
    date_created = db.column(db.DateTime, default=datetime.utcnow)


@app.route('/')
def hello():
    return "<h1>hi jalebiiiii</h1>"

@app.route('/contact-us')
def contact():
    return "contact us at viveksaindane71@gmail.com"


@app.route('/about-us')
def about():
    return "<h1>About Us</h1><p>Hello this is the about us page by html tags</p>"

@app.route('/template')
def template():
    return render_template('index.html')
















if __name__ == '__main__':
    app.run(debug=True,port=8080)




     