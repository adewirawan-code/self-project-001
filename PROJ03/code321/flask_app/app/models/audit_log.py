from app.extensions import db
<<<<<<< HEAD
from datetime import datetime

# Audit Log Model
class AuditLog(db.Model):
    __tablename__ = 'audit_logs'
    
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('tUser.userid'), nullable=False)
    action = db.Column(db.String(10), nullable=False)  # CREATE, UPDATE, DELETE
    table_name = db.Column(db.String(50), nullable=False)
    record_id = db.Column(db.Integer, nullable=False)
    old_values = db.Column(db.Text)
    new_values = db.Column(db.Text)
    ip_address = db.Column(db.String(45))
    user_agent = db.Column(db.Text)
    timestamp = db.Column(db.DateTime, default=datetime.utcnow)
    
    # Relationship to user
    user = db.relationship('User', backref=db.backref('audit_logs', lazy=True))
    
    # String representation
    def __repr__(self):
        return f'<AuditLog {self.action} {self.table_name}.{self.record_id} by User {self.user_id}>' 
=======
from sqlalchemy.dialects.mysql import JSON

# Audit log model
class AuditLog(db.Model):
    __tablename__ = 'audit_logs'
    
    log_id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('tUser.userid'), nullable=False)
    username = db.Column(db.String(64), nullable=False)
    action_type = db.Column(db.String(50), nullable=False)  # CREATE, UPDATE, DELETE, LOGIN, LOGOUT
    table_name = db.Column(db.String(50), nullable=False)
    record_id = db.Column(db.Integer)
    ip_address = db.Column(db.String(45), nullable=False)
    user_agent = db.Column(db.Text)
    old_values = db.Column(JSON)  # Store as JSON for flexibility
    new_values = db.Column(JSON)  # Store as JSON for flexibility
    changes_text = db.Column(db.Text)
    created_at = db.Column(db.TIMESTAMP, server_default=db.func.current_timestamp())
    
    # Relationship to user
    user = db.relationship('User', backref='audit_logs')

    def __repr__(self): # Representation for debugging
        return f'<AuditLog {self.action_type} {self.table_name} by {self.username}>'
    
    def to_dict(self): # 
        """Convert audit log to dictionary for API responses."""
        return {
            'log_id': self.log_id,
            'user_id': self.user_id,
            'username': self.username,
            'action_type': self.action_type,
            'table_name': self.table_name,
            'record_id': self.record_id,
            'ip_address': self.ip_address,
            'user_agent': self.user_agent,
            'old_values': self.old_values,
            'new_values': self.new_values,
            'changes_text': self.changes_text,
            'created_at': self.created_at.isoformat() if self.created_at else None # Format as ISO 8601
        }
>>>>>>> 03851832bcd949fcd9f12883f40fbf09a35607fb
