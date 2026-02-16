
from app import create_app
from models import Patient, db
import random
from datetime import datetime, timedelta

def update_clinical_data():
    app = create_app()
    with app.app_context():
        print("Starting clinical data update...")
        
        patients = Patient.query.all()
        print(f"Found {len(patients)} patients.")
        
        cancer_types_male = ['Prostate', 'Lung', 'Colorectal', 'Bladder', 'Melanoma', 'Kidney', 'Leukemia', 'Pancreatic']
        cancer_types_female = ['Breast', 'Lung', 'Colorectal', 'Uterine', 'Melanoma', 'Thyroid', 'Leukemia', 'Ovarian']
        stages_malignant = ['I', 'II', 'III', 'IV']
        stages_benign = ['0', 'I'] # Benign usually implies lower/no stage, but keeping I for consistency with dataset nature
        
        count = 0
        for patient in patients:
            # 1. Update Cancer Type based on Gender
            if patient.gender == 'Male':
                patient.cancer_type = random.choice(cancer_types_male)
            elif patient.gender == 'Female':
                patient.cancer_type = random.choice(cancer_types_female)
            else:
                patient.cancer_type = random.choice(cancer_types_male + cancer_types_female)
                
            # 2. Update Stage based on Tumor Type (existing data)
            # If we imported the data correctly, patient.tumor_type should be set.
            # However, looking at import_data.py, we did set it.
            if patient.tumor_type == 'Malignant':
                patient.stage = random.choice(stages_malignant)
            else:
                patient.stage = random.choice(stages_benign)
                
            # 3. Randomize Diagnosis Date (Last 5 years)
            days_ago = random.randint(0, 365 * 5)
            random_date = datetime.now() - timedelta(days=days_ago)
            patient.diagnosis_date = random_date.date()
            
            count += 1
            if count % 2000 == 0:
                print(f"Processed {count} patients...")
                
        db.session.commit()
        print(f"Successfully updated clinical data for {count} patients.")

if __name__ == "__main__":
    update_clinical_data()
