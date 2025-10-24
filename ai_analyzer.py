"""
Analyse des données de marché via ChatGPT (OpenAI API)
"""

from openai import OpenAI
import config
import re

class AIAnalyzer:
    """Classe pour analyser les données via ChatGPT"""
    
    def __init__(self):
        """Initialise le client OpenAI"""
        self.client = OpenAI(api_key=config.OPENAI_API_KEY)
        self.model = "gpt-4o-mini"  # Vous pouvez changer pour "gpt-4" si vous avez accès
    
    def analyze_market(self, market_data_text):
        """
        Envoie les données de marché à ChatGPT pour analyse
        
        Args:
            market_data_text (str): Données de marché formatées en texte
            
        Returns:
            tuple: (action, justification, reponse_complete) ou (None, None, None) en cas d'erreur
                   action: "BUY", "SELL" ou "HOLD"
                   justification: Texte expliquant la décision
                   reponse_complete: Réponse complète de ChatGPT
        """
        try:
            print("\n" + "="*80)
            print("📊 ENVOI DES DONNÉES À CHATGPT")
            print("="*80)
            print(market_data_text)
            print("="*80)
            
            # Créer le message pour ChatGPT
            messages = [
                {
                    "role": "system",
                    "content": """Tu es un expert en trading forex et analyse technique. 
                    Tu dois analyser les données de marché fournies et recommander une action de trading.
                    Tu dois OBLIGATOIREMENT commencer ta réponse par BUY:, SELL: ou HOLD: suivi de ta justification.
                    Sois concis et précis dans ton analyse."""
                },
                {
                    "role": "user",
                    "content": market_data_text
                }
            ]
            
            # Appeler l'API OpenAI
            response = self.client.chat.completions.create(
                model=self.model,
                messages=messages,
                temperature=0.7,
                max_tokens=500
            )
            
            # Extraire la réponse
            ai_response = response.choices[0].message.content.strip()
            
            print("\n" + "="*80)
            print("🤖 RÉPONSE DE CHATGPT")
            print("="*80)
            print(ai_response)
            print("="*80 + "\n")
            
            # Parser la réponse pour extraire l'action et la justification
            action, justification = self._parse_response(ai_response)
            
            return action, justification, ai_response
            
        except Exception as e:
            print(f"❌ Erreur lors de l'analyse IA: {str(e)}")
            return None, None, None
    
    def _parse_response(self, response):
        """
        Parse la réponse de ChatGPT pour extraire l'action et la justification
        
        Args:
            response (str): Réponse complète de ChatGPT
            
        Returns:
            tuple: (action, justification)
        """
        # Chercher BUY, SELL ou HOLD au début de la réponse
        response_upper = response.upper()
        
        action = None
        justification = response
        
        # Patterns de recherche
        patterns = [
            r'^(BUY|SELL|HOLD)\s*[:：-]\s*(.+)',
            r'^\*\*(BUY|SELL|HOLD)\*\*\s*[:：-]\s*(.+)',
            r'(BUY|SELL|HOLD)\s*[:：-]\s*(.+)',
        ]
        
        for pattern in patterns:
            match = re.search(pattern, response, re.IGNORECASE | re.MULTILINE)
            if match:
                action = match.group(1).upper()
                justification = match.group(2).strip()
                break
        
        # Si aucun pattern trouvé, chercher simplement le mot
        if action is None:
            if "BUY" in response_upper and "SELL" not in response_upper:
                action = "BUY"
            elif "SELL" in response_upper and "BUY" not in response_upper:
                action = "SELL"
            elif "HOLD" in response_upper:
                action = "HOLD"
            else:
                print("⚠️  Impossible de déterminer l'action depuis la réponse")
                action = "HOLD"
                justification = "Réponse non claire, pas d'action prise par sécurité"
        
        return action, justification
