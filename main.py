def afficher_menu():
    print("\n=== GESTION DES TÂCHES ===")
    print("1. Ajouter une tâche")
    print("2. Afficher les tâches")
    print("3. Rechercher une tâche")
    print("0. Quitter")


def main():
    taches = []

    while True:
        afficher_menu()
        choix = input("Votre choix : ").strip()

        if choix == "1":
            titre = input("Titre de la tâche : ").strip()
            if titre == "":
                print("Erreur : Le titre ne peut pas être vide.")
            else:
                taches.append(titre)
                print("Tâche ajoutée avec succès.")

        elif choix == "2":
            if len(taches) == 0:
                print("Aucune tâche enregistrée pour le moment.")
            else:
                print("\n--- LISTE DES TÂCHES ---")
                for i, tache in enumerate(taches, start=1):
                    print(f"{i}. {tache}")

        elif choix == "3":
            mot_cle = input("Entrez un mot-clé à rechercher : ").strip().lower()
            if mot_cle == "":
                print("Erreur : Le mot-clé ne peut pas être vide.")
            else:
                resultats = [t for t in taches if mot_cle in t.lower()]
                if len(resultats) == 0:
                    print("Aucune tâche ne correspond à ce mot-clé.")
                else:
                    print("\n--- RÉSULTATS DE LA RECHERCHE ---")
                    for tache in resultats:
                        print(f"- {tache}")

        elif choix == "0":
            print("Fermeture du programme. Au revoir !")
            break

        else:
            print("Erreur : Option invalide. Veuillez choisir entre 0, 1, 2 et 3.")


if __name__ == "__main__":
    main()
    # Mise à jour du projet