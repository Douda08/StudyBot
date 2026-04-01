# utils.py - Fonctions utilitaires
from datetime import datetime
import random

def get_current_time():
    """Retourne l'heure actuelle avec une phrase aléatoire"""
    now = datetime.now()
    heure_str = now.strftime("%H:%M:%S")
    
    phrases = [
        f"⏰ Il est exactement {heure_str}",
        f"🕐 Regardez votre montre : {heure_str}",
        f"📅 Nous sommes à {heure_str}",
        f"⌚ L'horloge indique {heure_str}",
        f"⏱️ {heure_str} précises !",
        f"🕒 Le temps passe... il est {heure_str}",
        f"🎯 Tic tac... {heure_str}",
        f"🤖 Selon mes calculs : {heure_str}",
        f"🌟 L'heure actuelle est {heure_str}",
        f"📢 Attention ! Il est {heure_str}"
    ]
    
    return random.choice(phrases)

def format_message(text):
    """Formate le texte avec des emojis"""
    emoji_map = {
        'revision': '📚',
        'examen': '📝',
        'temps': '⏰',
        'motivation': '💪',
        'memoire': '🧠',
        'stress': '😌',
        'organisation': '📋'
    }
    
    for word, emoji in emoji_map.items():
        if word in text.lower():
            text = text.replace(word, f"{emoji} {word}")
    
    return text