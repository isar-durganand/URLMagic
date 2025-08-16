import os
import string
import random
import logging
from flask import Flask, render_template, request, redirect, flash, url_for
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy.orm import DeclarativeBase
from werkzeug.middleware.proxy_fix import ProxyFix

# Configure logging for debugging
logging.basicConfig(level=logging.DEBUG)

class Base(DeclarativeBase):
    pass

db = SQLAlchemy(model_class=Base)

# Create the Flask app
app = Flask(__name__)
app.secret_key = os.environ.get("SESSION_SECRET", "dev-secret-key")
app.wsgi_app = ProxyFix(app.wsgi_app, x_proto=1, x_host=1)

# Configure the database
database_url = os.environ.get("DATABASE_URL")
if database_url and database_url.startswith("postgres://"):
    database_url = database_url.replace("postgres://", "postgresql://", 1)

app.config["SQLALCHEMY_DATABASE_URI"] = database_url or "sqlite:///urls.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
app.config["SQLALCHEMY_ENGINE_OPTIONS"] = {
    "pool_recycle": 300,
    "pool_pre_ping": True,
}

# Initialize the app with the extension
db.init_app(app)

def generate_short_code():
    """Generate a unique 6-character alphanumeric short code."""
    characters = string.ascii_letters + string.digits
    
    while True:
        short_code = ''.join(random.choice(characters) for _ in range(6))
        # Import here to avoid circular import
        from models import Urls
        # Check if the code already exists in the database
        existing = Urls.query.filter_by(short_code=short_code).first()
        if not existing:
            return short_code

@app.route('/', methods=['GET', 'POST'])
def index():
    """Main route for the URL shortener homepage."""
    if request.method == 'POST':
        long_url = request.form.get('long_url', '').strip()
        
        # Check if URL is empty
        if not long_url:
            flash('Please enter a valid URL.', 'error')
            return redirect(url_for('index'))
        
        # Import here to avoid circular import
        from models import Urls
        
        # Check if URL already exists in database
        existing_url = Urls.query.filter_by(long_url=long_url).first()
        if existing_url:
            short_url = request.url_root + existing_url.short_code
            return render_template('index.html', short_url=short_url, long_url=long_url)
        
        # Generate new short code and save to database
        short_code = generate_short_code()
        new_url = Urls(long_url=long_url, short_code=short_code)
        
        try:
            db.session.add(new_url)
            db.session.commit()
            short_url = request.url_root + short_code
            return render_template('index.html', short_url=short_url, long_url=long_url)
        except Exception as e:
            db.session.rollback()
            flash('An error occurred while shortening the URL. Please try again.', 'error')
            app.logger.error(f"Error saving URL: {e}")
            return redirect(url_for('index'))
    
    return render_template('index.html')

@app.route('/<short_code>')
def redirect_to_url(short_code):
    """Redirect short code to the original long URL."""
    from models import Urls
    url_entry = Urls.query.filter_by(short_code=short_code).first_or_404()
    return redirect(url_entry.long_url, code=301)

@app.shell_context_processor
def make_shell_context():
    """Make database and models available in flask shell."""
    from models import Urls
    return {'db': db, 'Urls': Urls}

# Initialize database tables
with app.app_context():
    # Import models to ensure they're registered
    import models  # noqa: F401
    db.create_all()

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
