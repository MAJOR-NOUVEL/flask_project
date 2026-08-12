from flask import Flask, render_template



app = Flask(__name__)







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
    app.run(debug=True,host='0.0.0.0')




     