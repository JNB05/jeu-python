# 1. Import the necessary libraries
import tkinter as tk
import random

# 2. Initialize the game window with appropriate dimensions and title
root = tk.Tk()
root.title("CHIFORMI - Phase 1")
root.geometry("400x450")

# 3. Set the background color of the window (Noir comme demandé)
root.config(bg="black")

# 4. Create a label for the game title and display it
# fg="white" est nécessaire pour voir le texte sur le fond noir
titre = tk.Label(root, text="CHIFORMI", font=("Arial", 16, "bold"), bg="black", fg="white")
titre.pack(pady=20)

# 5. Prompt the user to choose between rock, paper, or scissors
instruction = tk.Label(root, text="Faites votre choix :", bg="black", fg="white")
instruction.pack(pady=10)

# 6. Create buttons for the user to enter their choice (Remplaçant le champ de saisie)
btn_pierre = tk.Button(root, text="Pierre", width=15)
btn_pierre.pack(pady=5)

btn_feuille = tk.Button(root, text="Feuille", width=15)
btn_feuille.pack(pady=5)

btn_ciseaux = tk.Button(root, text="Ciseaux", width=15)
btn_ciseaux.pack(pady=5)

# 7. Generate a random selection for the computer
options = ["rock", "paper", "scissors"]

# 8. Assign the randomly generated selection to the variable comp_pick
comp_pick = random.choice(options)

# Lancement de la fenêtre
root.mainloop()