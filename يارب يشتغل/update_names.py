
from app import create_app
from models import Patient, db
import itertools

def update_patient_names():
    app = create_app()
    with app.app_context():
        # List of names provided by the user
        names_list = [
            "Ethan Foster", "Madison Bennett", "Jacob Coleman", "Avery Howard", "Logan Simmons",
            "Harper Russell", "Nathan Powell", "Stella Butler", "Isaac Barnes", "Eleanor Fisher",
            "Caleb Henderson", "Scarlett Reynolds", "Luke Bryant", "Hazel Coleman", "Dylan Alexander",
            "Nora Jenkins", "Owen Patterson", "Violet Long", "Jack Hughes", "Lillian Price",
            "Henry Bennett", "Aria Sanders", "Sebastian Murphy", "Brooklyn Ross", "Carter Morgan",
            "Savannah Reed", "Wyatt Peterson", "Addison Bailey", "Julian Cooper", "Everly Richardson",
            "Leo Cox", "Paisley Wood", "Miles Kelly", "Aurora Brooks", "Asher Ward", "Piper James",
            "Lincoln Gray", "Ruby Watson", "Hunter Bell", "Ivy Cooper", "Gabriel Scott", "Naomi Turner",
            "Isaiah Torres", "Delilah Phillips", "Eli Ramirez", "Clara Parker", "Noah Mitchell",
            "June Evans", "Adam Flores", "Reese Edwards", "Cameron Collins", "Autumn Stewart",
            "Evan Morris", "Quinn Rogers", "Jason Rivera", "Millie Cook", "Dominic Perry", "Elsie Foster",
            "Cole Bennett", "Tessa Howard", "Aaron Brooks", "Sienna Powell", "Blake Griffin", "Lola Barnes",
            "Jordan Simmons", "Freya Henderson", "Parker Lawson", "Daisy Reynolds", "Charles Kim",
            "Hallie Butler", "Vincent Gonzales", "Alina Fisher", "Theo Marshall", "Blair Jenkins",
            "Patrick Ortiz", "Macy Long", "Xavier Grant", "Rowan Price", "Trevor Knight", "Sadie Sanders",
            "Maxwell Cole", "Ophelia Ross", "Arthur Stone", "Kate Morgan", "Wesley Harper", "Nina Reed",
            "Ian Porter", "Olive Bailey", "Roman Diaz", "Callie Cooper", "Leonard Howard", "Phoebe Richardson",
            "Martin Lopez", "Wren Cox", "Scott Nguyen", "Greta Wood", "Bradley Kim", "Althea Kelly",
            "Alan Patel", "Beatrice Brooks", "Felix Young", "Isabelle Ward", "Oscar Turner", "Mara James",
            "Spencer Bell", "Esme Watson", "Julian Moore", "Eliza Parker", "Calvin White", "Thea Evans",
            "Edward Hall", "Mira Collins", "Dean Russell", "Skye Stewart", "Peter Miller", "Annabelle Morris",
            "Victor Sanchez", "Lyra Rogers", "Leon Carter", "Hope Rivera", "Raymond Cook", "Mabel Foster",
            "Philip Perry", "Juno Bennett", "Harvey Grant", "Iris Howard", "Simon Brooks", "Lila Powell",
            "Neil Reed", "Ember Barnes", "Louis Simmons", "Vera Henderson", "Colin Fisher", "Briar Reynolds",
            "Jared Butler", "Cleo Jenkins", "Marcus Long", "Rhea Price", "Nolan Sanders", "Zoey Ross",
            "Emilio Torres", "Fallon Morgan", "Perry Knight", "Selah Reed", "Andre Coleman", "Ainsley Bailey",
            "Ruben Ortiz", "Eliana Cooper", "Damian Gray", "Seraphina Richardson"
        ]
        
        # Create an iterator that cycles through the names endlessly
        names_cycle = itertools.cycle(names_list)
        
        print("Fetching all patients to replace names...")
        # Get all patients. If you only want to update "Patient X" placeholders, 
        # use: Patient.query.filter(Patient.full_name.like('Patient %')).all()
        # For now, I'll update all patients to ensure no "Patient X" remains.
        patients = Patient.query.all()
        
        print(f"Found {len(patients)} patients.")
        
        count = 0
        for patient in patients:
            # Assign the next name in the list
            patient.full_name = next(names_cycle)
            count += 1
            if count % 1000 == 0:
                print(f"Updated {count} records...")
        
        db.session.commit()
        print(f"Successfully updated {count} patient names.")

if __name__ == "__main__":
    update_patient_names()
