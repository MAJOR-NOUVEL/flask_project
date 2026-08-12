from flask import Flask
app = Flask(__name__)

@app.route('/')
def hello():
    return "Hello, World! and its people"


@app.route('/contact us')
def contact():
    return "contact us at viveksaindane71@gmail.com"


@app.route('/about us')
def about():
    return "<h1>About Us</h1><p>Hello this is the about us page by html tags</p>"

if __name__ == '__main__':
    app.run(debug=True,port=8080)


     