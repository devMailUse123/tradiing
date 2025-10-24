"""
Bot de trading principal qui coordonne MT5 et l'analyse IA
"""

from datetime import datetime
from mt5_handler import MT5Handler
from ai_analyzer import AIAnalyzer
import config

class TradingBot:
    """Bot de trading automatisé avec IA"""
    
    def __init__(self):
        """Initialise le bot de trading"""
        self.mt5 = MT5Handler()
        self.ai = AIAnalyzer()
        self.running = False
    
    def start(self):
        """Démarre le bot de trading"""
        try:
            print("\n" + "="*80)
            print("🚀 DÉMARRAGE DU BOT DE TRADING IA")
            print("="*80)
            print(f"Heure de démarrage: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
            print(f"Symbole: {config.SYMBOL}")
            print(f"Timeframe: {config.TIMEFRAME}")
            print(f"Volume: {config.VOLUME} lots")
            print(f"Stop Loss: {config.STOP_LOSS_PIPS} pips")
            print(f"Take Profit: {config.TAKE_PROFIT_PIPS} pips")
            print("="*80 + "\n")
            
            # Valider la configuration
            config.validate_config()
            
            # Se connecter à MT5
            if not self.mt5.connect():
                raise Exception("Impossible de se connecter à MT5")
            
            self.running = True
            print("✓ Bot démarré avec succès\n")
            
        except Exception as e:
            print(f"❌ Erreur lors du démarrage du bot: {str(e)}")
            self.stop()
            raise
    
    def stop(self):
        """Arrête le bot de trading"""
        print("\n" + "="*80)
        print("🛑 ARRÊT DU BOT DE TRADING")
        print("="*80)
        self.running = False
        self.mt5.disconnect()
        print("✓ Bot arrêté\n")
    
    def run_trading_cycle(self):
        """
        Exécute un cycle de trading complet:
        1. Récupère les données de marché
        2. Demande l'analyse à ChatGPT
        3. Exécute l'ordre si nécessaire
        """
        try:
            print("\n" + "="*80)
            print(f"📈 NOUVEAU CYCLE DE TRADING - {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
            print("="*80 + "\n")
            
            # Étape 1: Récupérer les données de marché
            print("Étape 1/4: Récupération des données de marché...")
            df, market_text = self.mt5.get_market_data()
            
            if df is None or market_text is None:
                print("❌ Impossible de récupérer les données, cycle abandonné")
                return
            
            # Étape 2: Analyser avec ChatGPT
            print("\nÉtape 2/4: Analyse des données par ChatGPT...")
            action, justification, full_response = self.ai.analyze_market(market_text)
            
            if action is None:
                print("❌ Impossible d'obtenir une décision de l'IA, cycle abandonné")
                return
            
            # Étape 3: Afficher la décision
            print("\nÉtape 3/4: Décision de trading")
            print("-" * 80)
            print(f"Action recommandée: {action}")
            print(f"Justification: {justification}")
            print("-" * 80)
            
            # Étape 4: Exécuter l'ordre si nécessaire
            print("\nÉtape 4/4: Exécution de l'ordre...")
            
            if action == "BUY" or action == "SELL":
                print(f"📊 Exécution d'un ordre {action}...")
                success = self.mt5.execute_order(action)
                
                if success:
                    print(f"✅ Ordre {action} exécuté avec succès!")
                else:
                    print(f"❌ Échec de l'exécution de l'ordre {action}")
                    
            elif action == "HOLD":
                print("⏸️  Pas d'action à prendre (HOLD)")
            else:
                print(f"⚠️  Action inconnue: {action}")
            
            print("\n" + "="*80)
            print("✓ CYCLE DE TRADING TERMINÉ")
            print("="*80 + "\n")
            
        except Exception as e:
            print(f"❌ Erreur durant le cycle de trading: {str(e)}")
            import traceback
            traceback.print_exc()
