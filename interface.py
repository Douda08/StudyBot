# interface.py - Interface graphique avec Tkinter
import tkinter as tk
from tkinter import scrolledtext, messagebox
from chatbot import StudyBot

class StudyBotGUI:
    def __init__(self):
        self.bot = StudyBot()
        self.root = None  # Initialiser root
        self.messages_area = None
        self.input_text = None
        self.send_btn = None
        self.reset_btn = None
        self.char_count = None
        self.typing_indicator = None
        self.is_typing = False
        self.setup_window()
        self.setup_ui()
        
    def setup_window(self):
        """Configure la fenêtre principale"""
        self.root = tk.Tk()
        self.root.title("StudyBot - Assistant Étudiant")
        self.root.geometry("800x600")
        self.root.configure(bg='#f8f9fa')
        self.root.resizable(True, True)
    
    def setup_ui(self):
        """Configure tous les éléments de l'interface"""
        # Header
        header_frame = tk.Frame(self.root, bg='#667eea', height=80)
        header_frame.pack(fill='x')
        header_frame.pack_propagate(False)
        
        # Titre
        title_label = tk.Label(
            header_frame,
            text="🤖 StudyBot",
            font=("Segoe UI", 20, "bold"),
            fg='white',
            bg='#667eea'
        )
        title_label.pack(side='left', padx=20, pady=20)
        
        # Sous-titre
        subtitle_label = tk.Label(
            header_frame,
            text="Ton assistant étudiant personnel",
            font=("Segoe UI", 10),
            fg='white',
            bg='#667eea'
        )
        subtitle_label.pack(side='left', padx=10)
        
        # Bouton reset
        self.reset_btn = tk.Button(
            header_frame,
            text="🔄",
            font=("Segoe UI", 14),
            bg='#9b59b6',
            fg='white',
            borderwidth=0,
            cursor='hand2',
            command=self.reset_chat
        )
        self.reset_btn.pack(side='right', padx=20, pady=20)
        
        # Zone des messages
        self.messages_area = scrolledtext.ScrolledText(
            self.root,
            wrap=tk.WORD,
            font=("Segoe UI", 11),
            bg='#f8f9fa',
            fg='#1f2937',
            borderwidth=0,
            highlightthickness=0
        )
        self.messages_area.pack(expand=True, fill='both', padx=20, pady=10)
        
        # Configurer les tags pour les messages
        self.messages_area.tag_config(
            'bot_avatar',
            foreground='#667eea',
            font=("Segoe UI", 10, "bold"),
            spacing3=5
        )
        self.messages_area.tag_config(
            'user_avatar',
            foreground='#10b981',
            font=("Segoe UI", 10, "bold"),
            spacing3=5
        )
        self.messages_area.tag_config(
            'bot_message',
            background='white',
            foreground='#1f2937',
            lmargin1=50,
            lmargin2=50,
            spacing3=10,
            borderwidth=1,
            relief='solid'
        )
        self.messages_area.tag_config(
            'user_message',
            background='#10b981',
            foreground='white',
            rmargin=50,
            lmargin1=50,
            lmargin2=50,
            spacing3=10,
            justify='right'
        )
        
        self.messages_area.config(state='disabled')
        
        # Zone de saisie
        input_frame = tk.Frame(self.root, bg='white', height=100)
        input_frame.pack(fill='x', side='bottom')
        input_frame.pack_propagate(False)
        
        # Textarea
        self.input_text = tk.Text(
            input_frame,
            height=3,
            font=("Segoe UI", 11),
            bg='white',
            fg='#1f2937',
            borderwidth=1,
relief='solid',
            wrap=tk.WORD
        )
        self.input_text.pack(side='left', fill='both', expand=True, padx=(20, 10), pady=10)
        
        # Bouton envoyer
        self.send_btn = tk.Button(
            input_frame,
            text="📤 Envoyer",
            font=("Segoe UI", 11, "bold"),
            bg='#667eea',
            fg='white',
            cursor='hand2',
            command=self.send_message
        )
        self.send_btn.pack(side='right', padx=(0, 20), pady=10)
        
        # Footer
        footer_frame = tk.Frame(self.root, bg='white', height=30)
        footer_frame.pack(fill='x', side='bottom')
        
        self.char_count = tk.Label(
            footer_frame,
            text="0/500",
            font=("Segoe UI", 9),
            fg='#6c757d',
            bg='white'
        )
        self.char_count.pack(side='left', padx=20)
        
        self.typing_indicator = tk.Label(
            footer_frame,
            text="",
            font=("Segoe UI", 9),
            fg='#667eea',
            bg='white'
        )
        self.typing_indicator.pack(side='right', padx=20)
        
        # Lier les événements
        self.input_text.bind('<KeyRelease>', self.update_char_count)
        self.input_text.bind('<Return>', self.on_enter_press)
        
        # Message de bienvenue
        self.add_welcome_message()
    
    def update_char_count(self, event=None):
        """Met à jour le compteur de caractères"""
        try:
            text = self.input_text.get("1.0", "end-1c")
            length = len(text)
            self.char_count.config(text=f"{length}/500")
            
            if length > 450:
                self.char_count.config(fg='#f59e0b')
            elif length > 480:
                self.char_count.config(fg='#ef4444')
            else:
                self.char_count.config(fg='#6c757d')
        except:
            pass
    
    def on_enter_press(self, event):
        """Gère l'appui sur Entrée"""
        if not event.state & 0x1:  # Shift non pressé
            self.send_message()
            return "break"
    
    def send_message(self):
        """Envoie le message"""
        try:
            message = self.input_text.get("1.0", "end-1c").strip()
            if not message or self.is_typing:
                return
            
            # Effacer l'input
            self.input_text.delete("1.0", "end")
            self.update_char_count()
            
            # Ajouter le message utilisateur
            self.add_message(message, 'user')
            
            # Simuler la frappe
            self.show_typing_indicator(True)
            self.is_typing = True
            self.send_btn.config(state='disabled')
            
            # Générer la réponse après un délai
            self.root.after(800, self.process_response, message)
        except Exception as e:
            print(f"Erreur send_message: {e}")
    
    def process_response(self, message):
        """Traite la réponse du bot"""
        try:
            response = self.bot.generate_response(message)
            self.show_typing_indicator(False)
            self.add_message(response, 'bot')
            self.is_typing = False
            self.send_btn.config(state='normal')
            self.scroll_to_bottom()
        except Exception as e:
            print(f"Erreur process_response: {e}")
    
    def add_welcome_message(self):
        """Ajoute le message de bienvenue"""
        welcome_msg = """Salut ! 👋 Je suis StudyBot, ton assistant étudiant. Je peux t'aider avec :

📚 Organisation des révisions
✏️ Conseils pour les examens
⏰ Gestion du temps
💡 Motivation et astuces
🕐 Donner l'heure

Comment puis-je t'aider aujourd'hui ?"""
        
        self.add_message(welcome_msg, 'bot')
    
    def add_message(self, content, sender):
        """Ajoute un message dans la zone de discussion"""
        try:
            self.messages_area.config(state='normal')
            
            # Ajouter l'avatar
            if sender == 'bot':
                avatar = "🤖 StudyBot"
                self.messages_area.insert('end', f"\n{avatar}\n", 'bot_avatar')
            else:
                avatar = "👤 Vous"
                self.messages_area.insert('end', f"\n{avatar}\n", 'user_avatar')
            
            # Ajouter le message
            if sender == 'bot':
                self.messages_area.insert('end', f"{content}\n", 'bot_message')
            else:
                self.messages_area.insert('end', f"{content}\n", 'user_message')
            
            self.messages_area.insert('end', "\n")
            self.messages_area.config(state='disabled')
            self.scroll_to_bottom()
        except Exception as e:
            print(f"Erreur add_message: {e}")
    
    def show_typing_indicator(self, show):
        """Affiche ou cache l'indicateur de frappe"""
        try:
            if show:
                self.typing_indicator.config(text="✍️ StudyBot écrit...")
            else:
                self.typing_indicator.config(text="")
        except:
            pass
    
    def scroll_to_bottom(self):
        """Fait défiler jusqu'en bas"""
        try:
            self.messages_area.see('end')
        except:
            pass
    
    def reset_chat(self):
        """Réinitialise la conversation"""
        try:
            if messagebox.askyesno("Confirmation", "Veux-tu vraiment effacer la conversation ?"):
                self.messages_area.config(state='normal')
                self.messages_area.delete("1.0", "end")
                self.messages_area.config(state='disabled')
                self.add_welcome_message()
        except Exception as e:
            print(f"Erreur reset_chat: {e}")
    
    def run(self):
        """Lance l'application"""
        if self.root:
            self.root.mainloop()