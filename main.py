import json
import os

FICHIER_SAUVEGARDE = "tasks.json"


def normaliser_taches(donnees):
    taches_propres = []
    if not isinstance(donnees, list):
        return taches_propres
    for item in donnees:
        if isinstance(item, str):
            titre = item.strip()
            if titre:
                taches_propres.append({"titre": titre, "terminee": False})
        elif isinstance(item, dict):
            titre = str(item.get("titre", "")).strip()
            if titre:
                taches_propres.append({
                    "titre": titre,
                    "terminee": bool(item.get("terminee", False))
                })
    return taches_propres


def charger_taches():
    if not os.path.exists(FICHIER_SAUVEGARDE):
        return []
    try:
        with open(FICHIER_SAUVEGARDE, "r", encoding="utf-8") as fichier:
            donnees = json.load(fichier)
            return normaliser_taches(donnees)
    except (json.JSONDecodeError, OSError):
        print("Avertissement : impossible de charger tasks.json. Liste vide initialisée.")
        return []


def sauvegarder_taches(taches):
    try:
        with open(FICHIER_SAUVEGARDE, "w", encoding="utf-8") as fichier:
            json.dump(taches, fichier, indent=4, ensure_ascii=False)
    except OSError:
        print("Avertissement : impossible d'enregistrer dans tasks.json.")


def afficher_menu():
    print("\n=== GESTION DES TÂCHES (V2) ===")
    print("1. Ajouter une tâche")
    print("2. Afficher les tâches")
    print("3. Rechercher une tâche")
    print("4. Modifier une tâche")
    print("5. Supprimer une tâche")
    print("6. Marquer une tâche comme terminée")
    print("0. Quitter")


def afficher_liste(taches, indices=None):
    if not taches:
        print("Aucune tâche enregistrée pour le moment.")
        return

    cibles = indices if indices is not None else list(range(len(taches)))
    if not cibles:
        print("Aucune tâche ne correspond à ce mot-clé.")
        return

    print("\n--- LISTE DES TÂCHES ---")
    for idx in cibles:
        tache = taches[idx]
        etat = "Terminée" if tache["terminee"] else "À faire"
        print(f"{idx + 1}. [{etat}] {tache['titre']}")


def demander_index(taches, action):
    if not taches:
        print("Aucune tâche enregistrée pour le moment.")
        return None
    afficher_liste(taches)
    saisie = input(f"Entrez le numéro de la tâche à {action} : ").strip()
    if not saisie.isdigit():
        print("Erreur : Veuillez entrer un numéro de tâche valide.")
        return None
    numero = int(saisie)
    if numero < 1 or numero > len(taches):
        print(f"Erreur : Aucune tâche ne porte le numéro {numero}.")
        return None
    return numero - 1


def modifier_tache(taches):
    idx = demander_index(taches, "modifier")
    if idx is None:
        return
    nouveau_titre = input("Entrez le nouveau titre de la tâche : ").strip()
    if not nouveau_titre:
        print("Erreur : Le titre ne peut pas être vide.")
        return
    taches[idx]["titre"] = nouveau_titre
    sauvegarder_taches(taches)
    print("Tâche modifiée avec succès.")


def supprimer_tache(taches):
    idx = demander_index(taches, "supprimer")
    if idx is None:
        return
    titre = taches[idx]["titre"]
    confirmation = input(f"Confirmer la suppression de « {titre} » ? (o/n) : ").strip().lower()
    if confirmation in ("o", "oui", "y", "yes"):
        taches.pop(idx)
        sauvegarder_taches(taches)
        print("Tâche supprimée avec succès.")
    else:
        print("Suppression annulée.")


def marquer_terminee(taches):
    idx = demander_index(taches, "marquer comme terminée")
    if idx is None:
        return
    if taches[idx]["terminee"]:
        print("Cette tâche est déjà marquée comme « Terminée ».")
        return
    taches[idx]["terminee"] = True
    sauvegarder_taches(taches)
    print("Tâche marquée comme « Terminée ».")


def main():
    taches = charger_taches()

    while True:
        afficher_menu()
        choix = input("Votre choix : ").strip()

        if choix == "1":
            titre = input("Titre de la tâche : ").strip()
            if titre == "":
                print("Erreur : Le titre ne peut pas être vide.")
            else:
                taches.append({"titre": titre, "terminee": False})
                sauvegarder_taches(taches)
                print("Tâche ajoutée avec succès.")

        elif choix == "2":
            afficher_liste(taches)

        elif choix == "3":
            mot_cle = input("Entrez un mot-clé à rechercher : ").strip().lower()
            if mot_cle == "":
                print("Erreur : Le mot-clé ne peut pas être vide.")
            else:
                indices = [
                    i for i, t in enumerate(taches)
                    if mot_cle in t["titre"].lower()
                ]
                if not indices:
                    print("Aucune tâche ne correspond à ce mot-clé.")
                else:
                    print("\n--- RÉSULTATS DE LA RECHERCHE ---")
                    for i in indices:
                        t = taches[i]
                        etat = "Terminée" if t["terminee"] else "À faire"
                        print(f"- [{etat}] {t['titre']}")

        elif choix == "4":
            modifier_tache(taches)

        elif choix == "5":
            supprimer_tache(taches)

        elif choix == "6":
            marquer_terminee(taches)

        elif choix == "0":
            sauvegarder_taches(taches)
            print("Fermeture du programme. Au revoir !")
            break

        else:
            print("Erreur : Option invalide. Veuillez choisir entre 0 et 6.")


if __name__ == "__main__":
    main()