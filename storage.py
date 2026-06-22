import json
import os

File_Name = "student.json"

#Load student from file
def load_students():
    if not os.path.exists(File_Name):
        return []
    
    with open(File_Name, "r") as file:
        try:
           return json.load(file)
        except:
            return []
        
#Save student into file
def save_students(students):
    with open(File_Name, "w") as file:
        json.dump(students, file, indent=4)