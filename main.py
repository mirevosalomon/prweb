from flask import Flask, render_template, request

app = Flask(__name__)

# Page principale
@app.route('/')
def index():
    return render_template('index.html')

# Page de connexion
@app.route('/login')
def login():
    return render_template('login.html')
    # Page d"accueil

if __name__ == '__main__':
    app.run(debug=True)

