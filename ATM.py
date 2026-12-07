import getpass
import os

# Chemin du fichier utilisateur
user_file = "utilisateurs.txt"

# Fonction pour charger les utilisateurs depuis le fichier
def load_users():
    users = {}
    try:
        with open(user_file, "r") as file:
            for line in file:
                username, pin, balance = line.strip().split(',')
                users[username] = {'pin': pin, 'balance': int(balance)}
    except FileNotFoundError:
        print("Le fichier des utilisateurs n'existe pas encore.")
    return users
# Fonction pour sauvegarder les utilisateurs dans le fichier
def save_users(users):
    with open(user_file, "w") as file:
        for username, info in users.items():
            file.write(f"{username},{info['pin']},{info['balance']}\n")

# Fonction principale de l'ATM
def atm_system():
    users = load_users()
    
    # Vérification de l'existence de l'utilisateur
    while True:
        username = input('\nENTREZ LE NOM D\'UTILISATEUR: ').lower()
        if username in users:
            break
        else:
            print("Nom d'utilisateur invalide.")

    # Vérification du PIN
    attempts = 0
    while attempts < 3:
        pin = input("ENTREZ LE CODE PIN: ")
        if pin == users[username]['pin']:
            print("Connexion réussie.")
            break
        else:
            attempts += 1
            print("PIN incorrect.")
    else:
        print("Trois tentatives échouées, carte bloquée.")
        return

    # Menu principal
    while True:
        print("\nSélectionnez une option :")
        print("1. Voir le solde")
        print("2. Retrait")
        print("3. Dépôt")
        print("4. Changer le PIN")
        print("5. Quitter")
        choice = input("Entrez votre choix : ")

        if choice == '1':
            print(f"Votre solde est de : {users[username]['balance']} euros")

        elif choice == '2':
            try:
                amount = int(input("Entrez le montant à retirer : "))
                if amount % 10 != 0:
                    print("Le montant doit être un multiple de 10.")
                elif amount > users[username]['balance']:
                    print("Solde insuffisant.")
                else:
                    users[username]['balance'] -= amount
                    print(f"Retrait réussi. Nouveau solde : {users[username]['balance']} euros")
                    save_users(users)
            except ValueError:
                print("Veuillez entrer un montant valide.")

        elif choice == '3':
            try:
                amount = int(input("Entrez le montant à déposer : "))
                if amount % 10 != 0:
                    print("Le montant doit être un multiple de 10.")
                else:
                    users[username]['balance'] += amount
                    print(f"Dépôt réussi. Nouveau solde : {users[username]['balance']} euros")
                    save_users(users)
            except ValueError:
                print("Veuillez entrer un montant valide.")

        elif choice == '4':
            new_pin = getpass.getpass("Entrez un nouveau PIN : ")
            if new_pin.isdigit() and len(new_pin) == 4 and new_pin != users[username]['pin']:
                confirm_pin = getpass.getpass("Confirmez le nouveau PIN : ")
                if new_pin == confirm_pin:
                    users[username]['pin'] = new_pin
                    print("PIN changé avec succès.")
                    save_users(users)
                else:
                    print("Les PIN ne correspondent pas.")
            else:
                print("Le nouveau PIN doit être différent et contenir 4 chiffres.")

        elif choice == '5':
            print("Déconnexion...")
            break

        else:
            print("Choix invalide. Veuillez réessayer.")

# Gestion des utilisateurs (ajouter, modifier, supprimer)
def manage_users():
    users = load_users()
    print("\nOptions de gestion des utilisateurs :")
    print("1. Ajouter un utilisateur")
    print("2. Supprimer un utilisateur")
    print("3. Quitter")
    choice = input("Entrez votre choix : ")

    if choice == '1':
        new_username = input("Entrez le nom d'utilisateur : ").lower()
        if new_username in users:
            print("L'utilisateur existe déjà.")
        else:
            new_pin = getpass.getpass("Entrez un code PIN : ")
            if new_pin.isdigit() and len(new_pin) == 4:
                initial_balance = int(input("Entrez le solde initial : "))
                users[new_username] = {'pin': new_pin, 'balance': initial_balance}
                print(f"Utilisateur {new_username} ajouté avec succès.")
                save_users(users)
            else:
                print("PIN invalide. Il doit contenir 4 chiffres.")
    
    elif choice == '2':
        del_username = input("Entrez le nom d'utilisateur à supprimer : ").lower()
        if del_username in users:
            del users[del_username]
            print(f"Utilisateur {del_username} supprimé avec succès.")
            save_users(users)
        else:
            print("Utilisateur non trouvé.")

    elif choice == '3':
        print("Retour au menu principal.")
    else:
        print("Choix invalide.")

# Exemple d'exécution
while True:
    print("\nBienvenue au système ATM")
    print("1. Accéder à l'ATM")
    print("2. Gestion des utilisateurs")
    print("3. Quitter")
    choix = input("Entrez votre choix : ")
    if choix == '1':
        atm_system()
    elif choix == '2':
        manage_users()
    elif choix == '3':
        print("Au revoir.")
        break
    else:
        print("Choix invalide. Réessayez.")