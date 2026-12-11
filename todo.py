"""Gestionnaire de tâches en ligne de commande."""
import json
import sys
from pathlib import Path

FICHIER = Path("taches.json")


def charger():
    if FICHIER.exists():
        return json.loads(FICHIER.read_text(encoding="utf-8"))
    return []


def sauvegarder(taches):
    FICHIER.write_text(json.dumps(taches, indent=2, ensure_ascii=False), encoding="utf-8")


def ajouter(texte):
    taches = charger()
    taches.append({"texte": texte, "faite": False})
    sauvegarder(taches)
    print(f"Tâche ajoutée : {texte}")


def lister():
    taches = charger()
    if not taches:
        print("Aucune tâche.")
    for numero, tache in enumerate(taches, start=1):
        case = "x" if tache["faite"] else " "
        print(f"{numero}. [{case}] {tache['texte']}")
        print(f"Total : {len(taches)} tâche(s)")

def rechercher(mot):
    taches = charger()
    for numero, tache in enumerate(taches, start=1):
        if mot.lower() in tache["texte"].lower():
            print(f"{numero}. {tache['texte']}")
            
def modifier(numero, texte):
    taches = charger()
    taches[numero - 1]["texte"] = texte
    sauvegarder(taches)
    print(f"Tâche {numero} modifiée : {texte}")
    
    
def aide():
    print("Usage : python todo.py <commande> [arguments]")
    print("Commandes : ajouter <texte>, lister, modifier <numéro> <texte>, aide")

def main():
    if len(sys.argv) < 2:
        aide()
        return
    commande = sys.argv[1]
    if commande == "ajouter":
        ajouter(" ".join(sys.argv[2:]))
    elif commande == "lister":
        lister()
    elif commande == "rechercher":
        rechercher(sys.argv[2])
    elif commande == "modifier":
        modifier(int(sys.argv[2]), " ".join(sys.argv[3:]))
    elif commande == "aide":
        aide()
    else:
        print(f"Commande inconnue : {commande}")




if __name__ == "__main__":
    main()