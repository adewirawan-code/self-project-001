from app.extensions import db  # Changed import

class BankAvailable(db.Model):
    __tablename__ = 'bank_available'
    
    id = db.Column('bank_id', db.Integer, primary_key=True)
    name = db.Column('bank_name', db.String(50), nullable=False)
    is_active = db.Column(db.Boolean, default=True)
    
    def __repr__(self):
        return f'<BankAvailable {self.name}>'
    
class BankRegistered(db.Model):
    __tablename__ = 'bank_registered'
    
    id = db.Column('reg_id', db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('tUser.userid'), nullable=False)
    bank_id = db.Column(db.Integer, db.ForeignKey('bank_available.bank_id'), nullable=False)
    email = db.Column(db.String(100), nullable=False)
    password_encrypted = db.Column(db.Text, nullable=False)
    created_at = db.Column(db.TIMESTAMP, server_default=db.func.current_timestamp())
    
    # Relationships
    user = db.relationship('User', foreign_keys=[user_id], backref='registered_banks')
    bank = db.relationship('BankAvailable', foreign_keys=[bank_id], backref='registered_users')
    
    def __repr__(self):
        return f'<BankRegistered User:{self.user_id} Bank:{self.bank_id}>'