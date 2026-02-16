
import csv
import os
from datetime import datetime
from app import create_app
from models import Patient, db

def import_data():
    app = create_app()
    with app.app_context():
        # Path to the CSV file
        csv_path = r'c:\Users\youmn\Desktop\يارب يشتغل\data\cancer patient data.csv'
        
        if not os.path.exists(csv_path):
            print(f"Error: File not found at {csv_path}")
            return

        print("Starting data import...")
        
        with open(csv_path, 'r') as file:
            reader = csv.reader(file)
            count = 0
            
            # Use headers if they exist, seemingly no headers based on inspection
            # If the first row is actually a header, we should skip it. 
            # But "1,52,Female..." looks like data.
            
            for row in reader:
                if len(row) < 7:
                    continue
                
                try:
                    # Mapping columns based on inspection:
                    # 0: ID -> anon_id
                    # 1: Age -> age
                    # 2: Gender -> gender
                    # 3: Tumor Size (float) -> skip
                    # 4: Tumor Type (Benign/Malignant) -> tumor_type
                    # 5: Biopsy Result (Positive/Negative) -> biopsy_result
                    # 6: Treatment Plan -> treatment_plan
                    
                    anon_id = str(row[0])
                    age = int(row[1])
                    gender = row[2]
                    # tumor_size = row[3]
                    tumor_type = row[4]
                    biopsy_result = row[5]
                    treatment_plan = row[6]
                    
                    # Check if patient already exists
                    if Patient.query.filter_by(anon_id=anon_id).first():
                        print(f"Skipping existing patient {anon_id}")
                        continue

                    # Create new patient
                    # Fill missing required fields with placeholders
                    new_patient = Patient(
                        full_name=f"Patient {anon_id}",
                        age=age,
                        gender=gender,
                        cancer_type="General", # Default as not in CSV
                        diagnosis_date=datetime.now().date(),
                        stage="Unknown", # Default as not in CSV
                        treatment_plan=treatment_plan,
                        anon_id=anon_id,
                        tumor_type=tumor_type,
                        biopsy_result=biopsy_result
                    )
                    
                    db.session.add(new_patient)
                    count += 1
                    
                    if count % 100 == 0:
                        db.session.commit()
                        print(f"Imported {count} patients...")
                        
                except Exception as e:
                    print(f"Error processing row {row}: {e}")
            
            db.session.commit()
            print(f"Successfully imported {count} patients.")

if __name__ == "__main__":
    import_data()
