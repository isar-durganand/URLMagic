from app import db

class Urls(db.Model):
    """Database model for storing URL mappings."""
    __tablename__ = 'urls'
    
    id = db.Column(db.Integer, primary_key=True)
    long_url = db.Column(db.String(2048), nullable=False)
    short_code = db.Column(db.String(6), unique=True, nullable=False, index=True)
    
    def __repr__(self):
        return f'<Urls {self.short_code}: {self.long_url}>'
