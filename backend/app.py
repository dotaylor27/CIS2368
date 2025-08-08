from flask import Flask, render_template
from flask_cors import CORS
from login import login
from floor import floor_bp
from rooms import room_bp
from residents import resident_bp

app = Flask(__name__, template_folder='../frontend/templates')
CORS(app)

# Login API route
app.add_url_rule('/login', 'login', login, methods=['POST'])

# Register API Blueprints
app.register_blueprint(floor_bp)
app.register_blueprint(room_bp)
app.register_blueprint(resident_bp)

# Frontend page routes
@app.route('/')
def login_page():
    return render_template('login.html')

@app.route('/floors')
def floors_page():
    return render_template('floors.html')

@app.route('/rooms')
def rooms_page():
    return render_template('rooms.html')

@app.route('/residents')
def residents_page():
    return render_template('residents.html')

if __name__ == '__main__':
    app.run(debug=True)