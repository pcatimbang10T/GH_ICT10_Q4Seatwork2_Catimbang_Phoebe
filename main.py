from pyscript import display, document

# Classmate class
class Classmate:
    def __init__(self, name, section, favorite_subject):
        self.name = name
        self.section = section
        self.favorite_subject = favorite_subject

    def introduce(self):
        return f"Hi! I am {self.name} from {self.section}. My favorite subject is {self.favorite_subject}."



# list to store classmates
classmates = [
    Classmate("Calvin", "Topaz", "Math"),
    Classmate("Simran", "Topaz", "TLE"),
    Classmate("Leona", "Topaz", "PE"),
    Classmate("Shino", "Topaz", "Science"),
    Classmate("Harmony", "Topaz", "Music"),
]


# function to display list
def show_list(event=None):
    document.getElementById("output").innerHTML = ""
    for c in classmates:
        display(c.introduce(), target="output")


# function to add classmate
def add_classmate(event):
    name = document.getElementById("name").value
    section = document.getElementById("section").value
    subject = document.getElementById("subject").value

    new_classmate = Classmate(name, section, subject)
    classmates.append(new_classmate)

    # clear inputs
    document.getElementById("name").value = ""
    document.getElementById("section").value = ""
    document.getElementById("subject").value = ""

    # refresh list
    show_list()