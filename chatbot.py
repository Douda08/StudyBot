# chatbot.py - Logique du chatbot
import random
from utils import get_current_time, format_message

class StudyBot:
    def init(self):
        self.conversation_history = []
    
    def generate_response(self, user_message):
        """Génère une réponse basée sur le message utilisateur"""
        msg = user_message.lower()
        
        # Vérifier si l'utilisateur demande l'heure
        if any(word in msg for word in ['heure', 'temps', 'horloge', 'tic tac', 'quelle heure', 'il est quelle']):
            return get_current_time()
        
        # Réponses basées sur les mots-clés
        responses = {
            'bonjour|salut|coucou|hey|hello': [
                'Salut ! 👋 Comment vas-tu ? Je suis là pour t\'aider dans tes études !',
                'Hey ! 😊 En quoi puis-je t\'aider aujourd\'hui ?',
                'Bonjour ! 🌟 Prêt à travailler ?',
                'Coucou ! ✨ Comment se passe ta journée d\'études ?'
            ],
            
            'comment ça va|ça va|comment vas-tu': [
                'Super ! Je suis prêt à t\'aider ! Et toi, comment se passent tes études ?',
                'Je vais bien, merci ! 😊 Qu\'est-ce que tu étudies en ce moment ?',
                'Tout va bien du côté de StudyBot ! Et toi, besoin d\'aide ?'
            ],
            
            'révision|réviser|apprendre|étudier': [
                'Pour bien réviser, je te conseille :\n\n📚 Faire des fiches de révision\n🍅 Utiliser la technique Pomodoro (25 min travail, 5 min pause)\n🔄 Revoir tes cours régulièrement\n✏️ Faire des exercices pratiques\n\nBesoin de plus de détails sur une méthode ?'
            ],
            
            'examen|partiel|contrôle|test': [
                '🎯 Pour réussir tes examens :\n\n📅 Commence à réviser 2 semaines avant\n📝 Fais des annales des années précédentes\n⏰ Dors suffisamment la veille (au moins 7h)\n🍎 Mange équilibré le jour J\n🧘‍♂️ Prends le temps de respirer avant l\'épreuve\n\nVeux-tu un planning de révision personnalisé ?'
            ],
            
            'temps|organisation|planning|gérer': [
                '⏰ Pour mieux t\'organiser :\n\n✅ Établis une to-do list quotidienne\n📱 Utilise un agenda ou une app (Google Calendar, Trello)\n🎯 Fixe-toi des objectifs SMART\n🧘‍♂️ N\'oublie pas les pauses toutes les 45min\n📊 Priorise tes tâches (urgent vs important)\n\nJe peux t\'aider à créer un planning sur mesure !'
            ],
            
            'motivation|découragé|fatigué|abandon': [
                '💪 Je comprends, les études peuvent être difficiles...\n\nRappelle-toi :\n✨ Chaque petit pas compte\n🌿 Fais une pause et respire profondément\n🎯 Visualise tes objectifs et pourquoi tu as commencé\n🌟 Tu es capable de grandes choses !\n🤝 Parle-en à tes proches si besoin\n\nBesoin de conseils pour rester motivé ?'
            ],
            
            'mémoire|oublie|retenir|apprendre vite': [
                '🧠 Pour améliorer ta mémoire :\n\n📝 Révise de façon espacée (1j, 3j, 7j, 30j)\n🎭 Utilise des moyens mnémotechniques\n🔄 Reformule avec tes propres mots\n📚 Fais des cartes mentales (mind maps)\n💤 Dors bien (le cerveau consolide la mémoire pendant le sommeil)\n\nVeux-tu des exemples de moyens mnémotechniques ?'
            ],
            
            'stress|stressé|anxieux|panique': [
                '😌 Le stress est normal, voici comment le gérer :\n\n🧘‍♀️ Respire profondément (5 sec inspire, 5 sec expire)\n🚶‍♀️ Fais une courte marche de 10 minutes\n🎵 Écoute de la musique calme ou de la nature\n📝 Note tes inquiétudes sur papier\n💪 Souviens-toi que tu as déjà réussi par le passé\n\nJe suis là pour toi !'
            ],
            
            'merci|thanks|sympa|génial': [
                'Avec plaisir ! 😊 N\'hésite pas si tu as d\'autres questions. Bon courage dans tes études ! 🎓',
                'De rien ! C\'est toujours un plaisir d\'aider un étudiant motivé ! 💪✨',
                'Content d\'avoir pu t\'aider ! 🌟 À bientôt pour de nouvelles aventures académiques !'
            ],
            
            'aide|help|peux-tu|pourrais-tu': [
                '🤝 Bien sûr ! Je peux t\'aider avec :\n\n📚 L\'organisation des révisions\n✏️ Des conseils pour les examens\n😌 La gestion du stress\n🧠 Des techniques de mémorisation\n⏰ La gestion du temps\n💪 La motivation\n\nDe quoi as-tu besoin précisément ?'
            ],
            
            'cours|matière|maths|français|anglais': [
                '📖 Pour réussir dans tes cours :\n\n✅ Prends des notes structurées\n🔄 Relève-toi régulièrement\n👥 Forme un groupe d\'étude\n🎥 Regarde des vidéos explicatives\n📚 Utilise des ressources en ligne (Khan Academy, YouTube)\n\nQuelle matière te pose problème ?'
            ]
        }
        
        # Vérifier les mots-clés
        for pattern, replies in responses.items():
            if any(keyword in msg for keyword in pattern.split('|')):
                return random.choice(replies)
        
        # Réponses par défaut
        default_responses = [
            '🤔 Intéressant ! Peux-tu me donner plus de détails pour que je puisse mieux t\'aider ?',
            '💡 Je vois. Est-ce que tu veux des conseils pour mieux étudier ce sujet ?',
            '✨ D\'accord ! En quoi puis-je t\'aider précisément avec ça ?',
            '🎯 Je comprends. Veux-tu que je te donne des astuces pour progresser ?',
            '📚 Parlons-en ! Qu\'est-ce qui te bloque exactement dans ce sujet ?'
        ]
        
        return random.choice(default_responses)
    
    def add_to_history(self, user_msg, bot_response):
        """Ajoute la conversation à l'historique"""
        self.conversation_history.append({
            'user': user_msg,
            'bot': bot_response
        })
    
    def get_history(self):
        """Retourne l'historique des conversations"""
        return self.conversation_history