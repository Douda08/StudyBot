# main.py - Point d'entrée principal
from interface import StudyBotGUI

def main():
    """Fonction principale"""
    try:
        app = StudyBotGUI()
        app.run()
    except Exception as e:
        print(f"Erreur: {e}")
        input("Appuyez sur Entrée pour quitter...")

if __name__ == "__main__":
    main()