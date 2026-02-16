from extensions import db
from flask_login import UserMixin
from werkzeug.security import generate_password_hash, check_password_hash
class User(UserMixin, db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(150), unique=True, nullable=False)
    password_hash = db.Column(db.String(256), nullable=False)

    def set_password(self, password):
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(self.password_hash, password)

class Patient(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    full_name = db.Column(db.String(150), nullable=False)
    age = db.Column(db.Integer, nullable=False)
    gender = db.Column(db.String(20), nullable=False)
    cancer_type = db.Column(db.String(100), nullable=False)
    diagnosis_date = db.Column(db.Date, nullable=False)
    stage = db.Column(db.String(50), nullable=False)
    treatment_plan = db.Column(db.Text, nullable=True)
    anon_id = db.Column(db.String(50), unique=True, nullable=False)
    tumor_type = db.Column(db.String(20), nullable=False)  # Benign or Malignant
    biopsy_result = db.Column(db.String(20), nullable=False) # Positive or Negative

    def to_dict(self):
        return {
            'id': self.id,
            'full_name': self.full_name,
            'age': self.age,
            'gender': self.gender,
            'cancer_type': self.cancer_type,
            'diagnosis_date': self.diagnosis_date.isoformat() if self.diagnosis_date else None,
            'stage': self.stage,
            'treatment_plan': self.treatment_plan,
            'anon_id': self.anon_id,
            'tumor_type': self.tumor_type,
            'biopsy_result': self.biopsy_result
        }
