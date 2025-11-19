from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/submit', methods=['POST'])
def submit():
    name = request.form['name']
    email = request.form['email']
    message = request.form['message']
    return f"""
        <h2>Thank you, {name}!</h2>
        <p>Your message has been received.</p>
        <p>Email: {email}</p>
        <p>Message: {message}</p>
    """

if __name__ == '__main__':
    app.run(debug=True)
