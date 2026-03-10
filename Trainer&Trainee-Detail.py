

import time

# --- Beautiful Borders & Colors ---
def header(text):
    print("\n" + "╔" + "═" * 65 + "╗")
    print(f"║ {text.center(63)} ║")
    print("╚" + "═" * 65 + "╝")

# --- Trainer Profile ---
class Trainer:
    def __init__(self):
        self.details = {
            "Name": "Akbar Ali",
            "Role": "Professional IT Trainer & Mentor",
            "Company": "ATechSquare",
            "Skills": "Python, Django, AI, ML, Cybersecurity",
            "LinkedIn": "https://www.linkedin.com/in/akbar-ali-3a2703195/"
        }

    def show(self):
        header("MEET YOUR TRAINER")
        for key, value in self.details.items():
            print(f"  ➤ {key:<10}: {value}")
        print("\n  1" \
        " Hold 'Ctrl' and Click the link above to visit profile.")
        print("═" * 67)

# --- Trainee Profile (Rubina) ---
class Trainee:
    def __init__(self):
        self.name = "Rubina"
        self.email = "skillszone.khr2.0m@gmail.com"
        self.goal = "Mastering Python Development"
        # Updated with your actual LinkedIn link
        self.linkedin = "https://www.linkedin.com/in/rubina-bibi-b87578359"

    def show(self):
        header("TRAINEE PROFILE (RUBINA)")
        print(f"  👤 Name     : {self.name}")
        print(f"  📧 Email    : {self.email}")
        print(f"  🎯 Goal     : {self.goal}")
        print(f"  🔗 LinkedIn : {self.linkedin}")
        print("\n  🚀 Hold 'Ctrl' and Click to follow my journey on LinkedIn!")
        print("═" * 67)

# --- Student System Functions ---
students = []

def add_student():
    header("ADD NEW STUDENT")
    name = input("  Enter Name: ")
    roll = input("  Enter Roll No: ")
    marks = input("  Enter Marks: ")
    students.append({"name": name, "roll": roll, "marks": marks})
    print("\n  ✨ Student Saved Successfully!")

def search_student():
    header("SEARCH STUDENT RECORD")
    roll_to_find = input("  Enter Roll No to Search: ")
    found = False
    for s in students:
        if s['roll'] == roll_to_find:
            print(f"\n   Match Found!")
            print(f"  Name: {s['name']} | Marks: {s['marks']}")
            found = True
            break
    if not found:
        print("   No student found with that Roll Number.")

def show_students():
    header("ALL REGISTERED STUDENTS")
    if not students:
        print("  [!] No records found.")
    else:
        print(f"  {'Roll':<10} | {'Name':<20} | {'Marks':<10}")
        print("  " + "-" * 45)
        for s in students:
            print(f"  {s['roll']:<10} | {s['name']:<20} | {s['marks']:<10}")
    print("═" * 67)

# --- Main Interface ---
def start_app():
    # Show Trainer info first automatically
    Trainer().show()
    time.sleep(1)
   
    while True:
        header("STUDENT MANAGEMENT MENU")
        print("  1️⃣  Add Student")
        print("  2️⃣  View All Students")
        print("  3️⃣  Search Student (By Roll No)")
        print("  4️⃣  Trainer Details")
        print("  5️⃣  My Profile (Rubina)")
        print("  6️⃣  Exit")
       
        choice = input("\n  Select Option (1-6): ")

        if choice == '1': add_student()
        elif choice == '2': show_students()
        elif choice == '3': search_student()
        elif choice == '4': Trainer().show()
        elif choice == '5': Trainee().show()
        elif choice == '6':
            print("\n  SkillsZone... Goodbye! ")
            break
        else:
            print("\n   Invalid input! Please choose 1-6.")

if __name__ == "__main__":
    start_app()