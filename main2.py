from pyscript import document
import random

def intrams_checker(e):
    output = document.getElementById("output")
    team_img = document.getElementById("teamImage")

    output.innerHTML = ""
    team_img.classList.add("d-none")
    team_img.src = ""

    registration = document.querySelector('input[name="registration"]:checked')
    clearance = document.querySelector('input[name="clearance"]:checked')
    grade = int(document.getElementById("level").value)
    section = document.getElementById("section").value

    if registration is None or clearance is None:
        output.innerHTML = "⚠️ Please answer all the questions."
        return

    if registration.value != "registered":
        output.innerHTML = "❌ Not eligible. Please complete the online Intramurals registration."
        return

    if clearance.value != "cleared":
        output.innerHTML = "❌ Not eligible. Please secure a medical clearance from the clinic."
        return

    if grade in [8, 9] and section == "ruby":
        team, img = "Blue Bears", "bears.png"

    elif grade in [8, 9] and section == "emerald":
        team, img = "Red Bulldogs", "bulldogs.png"

    elif grade in [7, 10] and section == "ruby":
        team, img = "Yellow Tigers", "tigers.png"

    elif grade in [7, 10] and section == "emerald":
        team, img = "Green Hornets", "hornets.png"

    elif grade == 11 and section == "amorsolo":
        team, img = random.choice([
            ("Blue Bears", "bears.png"),
            ("Red Bulldogs", "bulldogs.png"),
            ("Yellow Tigers", "tigers.png"),
            ("Green Hornets", "hornets.png")
        ])

    elif grade == 12 and section == "jose":
        team, img = random.choice([
            ("Blue Bears", "bears.png"),
            ("Red Bulldogs", "bulldogs.png"),
            ("Yellow Tigers", "tigers.png"),
            ("Green Hornets", "hornets.png")
        ])
    else:
        output.innerHTML = "❌ Not eligible. Section does not match Intramurals categories."
        return

    output.innerHTML = (
        "You are eligible to join the Intramurals!<br>"
        f"Your assigned team is <strong>{team}</strong>"
    )

    team_img.src = img
    team_img.classList.remove("d-none")