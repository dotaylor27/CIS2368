from flask import Flask, render_template
from flask_cors import CORS
from auth import login
from floor import floor_bp
from room import room_bp
from resident import resident_bp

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
    return render_template('login.ejs')

@app.route('/floors')
def floors_page():
    return render_template('floors.ejs')

@app.route('/rooms')
def rooms_page():
    return render_template('rooms.ejs')

@app.route('/residents')
def residents_page():
    return render_template('residents.ejs')

if __name__ == '__main__':
    app.run(debug=True)