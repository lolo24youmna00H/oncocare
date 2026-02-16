from flask import Flask, render_template, request, redirect, url_for, flash, jsonify
from sqlalchemy import func
from extensions import db, login_manager
from models import User, Patient
from flask_login import login_user, login_required, logout_user, current_user
from datetime import datetime
import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def create_app():
    app = Flask(__name__)
    app.config['SECRET_KEY'] = 'dev-secret-key-change-in-production'
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///oncocare.db'
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

    db.init_app(app)
    login_manager.init_app(app)

    @login_manager.user_loader
    def load_user(user_id):
        return User.query.get(int(user_id))

    # --- Routes ---

    @app.route('/')
    def index():
        if current_user.is_authenticated:
            return redirect(url_for('dashboard'))
        return redirect(url_for('login'))

    @app.route('/login', methods=['GET', 'POST'])
    def login():
        if current_user.is_authenticated:
            return redirect(url_for('dashboard'))
        
        if request.method == 'POST':
            username = request.form.get('username')
            password = request.form.get('password')
            user = User.query.filter_by(username=username).first()
            if user and user.check_password(password):
                login_user(user)
                return redirect(url_for('dashboard'))
            flash('Invalid username or password', 'error')
        
        return render_template('login.html')

    @app.route('/logout')
    @login_required
    def logout():
        logout_user()
        return redirect(url_for('login'))

    @app.route('/dashboard')
    @login_required
    def dashboard():
        # Optimized Data for analysis using SQL aggregations
        total_patients = Patient.query.count()
        
        # Cancer Type Counts
        cancer_type_stats = db.session.query(Patient.cancer_type, func.count(Patient.id)).group_by(Patient.cancer_type).all()
        cancer_type_counts = dict(cancer_type_stats)
        
        # Stage Counts
        stage_stats = db.session.query(Patient.stage, func.count(Patient.id)).group_by(Patient.stage).all()
        stage_counts = dict(stage_stats)
        
        # Age Data (fetching only age column)
        age_results = db.session.query(Patient.age).all()
        age_data = [r[0] for r in age_results]

        return render_template('dashboard.html', 
                               total_patients=total_patients,
                               cancer_type_counts=cancer_type_counts,
                               stage_counts=stage_counts,
                               age_data=age_data)

    @app.route('/patients')
    @login_required
    def view_patients():
        search_query = request.args.get('search', '').lower()
        query = Patient.query
        
        if search_query:
            conditions = [
                Patient.full_name.ilike(f'%{search_query}%'),
                Patient.cancer_type.ilike(f'%{search_query}%'),
                Patient.stage.ilike(f'%{search_query}%'),
                Patient.anon_id.ilike(f'%{search_query}%')
            ]
            
            # If search query is a number, also search by ID
            if search_query.isdigit():
                conditions.append(Patient.id == int(search_query))
                
            query = query.filter(db.or_(*conditions))
        
        # Pagination
        page = request.args.get('page', 1, type=int)
        per_page = 20
        pagination = query.paginate(page=page, per_page=per_page, error_out=False)
        patients = pagination.items
            
        return render_template('view_patients.html', patients=patients, pagination=pagination)

    @app.route('/add_patient', methods=['GET', 'POST'])
    @login_required
    def add_patient():
        if request.method == 'POST':
            try:
                full_name = request.form.get('full_name')
                if not full_name:
                    flash('Patient Name is required', 'error')
                    return redirect(url_for('add_patient'))

                # Optional fields with defaults
                age = int(request.form.get('age', 0) or 40)
                gender = request.form.get('gender', 'Other')
                diagnosis_date_str = request.form.get('diagnosis_date')
                if diagnosis_date_str:
                    diagnosis_date = datetime.strptime(diagnosis_date_str, '%Y-%m-%d').date()
                else:
                    diagnosis_date = datetime.now().date()
                
                stage = request.form.get('stage', 'I')
                treatment_plan = request.form.get('treatment_plan', '')
                tumor_type = request.form.get('tumor_type', 'Benign')
                biopsy_result = request.form.get('biopsy_result', 'Negative')
                
                # Auto-generate Anon ID (Format: P-YYYYMMDD-HHMMSS)
                anon_id = f"P-{datetime.now().strftime('%Y%m%d-%H%M%S')}"
                
                # Ensure uniqueness (add index if collision)
                if Patient.query.filter_by(anon_id=anon_id).first():
                    anon_id = f"P-{datetime.now().strftime('%Y%m%d-%H%M%S%f')}"
                
                # Handle Cancer Type
                cancer_type_input = request.form.get('cancer_type', 'General')
                if cancer_type_input == 'Other':
                    cancer_type = request.form.get('other_cancer_type', 'General')
                else:
                    cancer_type = cancer_type_input

                new_patient = Patient(
                    full_name=full_name,
                    age=age,
                    gender=gender,
                    cancer_type=cancer_type,
                    diagnosis_date=diagnosis_date,
                    stage=stage,
                    treatment_plan=treatment_plan,
                    anon_id=anon_id,
                    tumor_type=tumor_type,
                    biopsy_result=biopsy_result
                )
                db.session.add(new_patient)
                db.session.commit()
                flash(f'Patient "{full_name}" added successfully!', 'success')
                return redirect(url_for('view_patients'))
            except Exception as e:
                flash(f'Error adding patient: {str(e)}', 'error')
        
        return render_template('add_patient.html')

    @app.route('/edit_patient/<int:id>', methods=['GET', 'POST'])
    @login_required
    def edit_patient(id):
        patient = Patient.query.get_or_404(id)
        if request.method == 'POST':
            try:
                patient.full_name = request.form.get('full_name')
                patient.age = int(request.form.get('age', patient.age))
                patient.gender = request.form.get('gender', patient.gender)
                
                cancer_type_input = request.form.get('cancer_type')
                if cancer_type_input == 'Other':
                    patient.cancer_type = request.form.get('other_cancer_type', 'General')
                else:
                    patient.cancer_type = cancer_type_input or 'General'

                patient.diagnosis_date = datetime.strptime(request.form.get('diagnosis_date'), '%Y-%m-%d').date()
                patient.stage = request.form.get('stage', patient.stage)
                patient.treatment_plan = request.form.get('treatment_plan', '')
                patient.tumor_type = request.form.get('tumor_type', 'Benign')
                patient.biopsy_result = request.form.get('biopsy_result', 'Negative')

                # Anon ID should ideally not be editable easily or requires uniqueness check again if changed
                # keeping it read-only or just uneditable in UI is simpler, but if we edit it:
                new_anon_id = request.form['anon_id']
                if new_anon_id != patient.anon_id:
                     if Patient.query.filter_by(anon_id=new_anon_id).first():
                        flash('Invalid: Anon ID already exists', 'error')
                        return redirect(url_for('edit_patient', id=id))
                     patient.anon_id = new_anon_id

                db.session.commit()
                flash('Patient details updated successfully!', 'success')
                return redirect(url_for('view_patients'))
            except Exception as e:
                flash(f'Error updating patient: {str(e)}', 'error')

        return render_template('edit_patient.html', patient=patient)

    @app.route('/delete_patient/<int:id>', methods=['POST'])
    @login_required
    def delete_patient(id):
        patient = Patient.query.get_or_404(id)
        try:
            db.session.delete(patient)
            db.session.commit()
            flash('Patient record deleted successfully!', 'success')
        except Exception as e:
            flash(f'Error deleting patient: {str(e)}', 'error')
        return redirect(url_for('view_patients'))

    @app.route('/ai_assistant')
    @login_required
    def ai_assistant():
        return render_template('ai_assistant.html')

    @app.route('/api/chat', methods=['POST'])
    @login_required
    def chat():
        data = request.json
        user_message = data.get('message')
        
        if not user_message:
            return jsonify({'error': 'No message provided'}), 400
            
        try:
            # Context for AI
            total_patients = Patient.query.count()
            cancer_stats = db.session.query(Patient.cancer_type, func.count(Patient.id)).group_by(Patient.cancer_type).all()
            context = f"System Context: {total_patients} total patients. Distribution: {dict(cancer_stats)}."

            response = client.chat.completions.create(
                model="gpt-4o",
                messages=[
                    {"role": "system", "content": f"You are OncoCare AI, an expert oncology assistant. {context}"},
                    {"role": "user", "content": user_message}
                ]
            )
            return jsonify({'response': response.choices[0].message.content})
        except Exception as e:
            return jsonify({'error': str(e)}), 500

    # Create tables and default user if not exists
    with app.app_context():
        db.create_all()
        if not User.query.filter_by(username='doctor').first():
            print("Creating default user 'doctor' with password 'password'")
            admin = User(username='doctor')
            admin.set_password('password')
            db.session.add(admin)
            db.session.commit()

    return app

if __name__ == '__main__':
    app = create_app()
    app.run(debug=True)
