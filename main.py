"""
Point d'entrée principal du bot de trading
Lance le bot et configure le scheduler pour exécuter les cycles de trading
"""

import schedule
import time
import signal
import sys
from trading_bot import TradingBot
import config

# Instance globale du bot
bot = None

def signal_handler(sig, frame):
    """
    Gère l'arrêt propre du bot lors de Ctrl+C
    
    Args:
        sig: Signal reçu
        frame: Frame actuel
    """
    print("\n\n⚠️  Signal d'arrêt reçu (Ctrl+C)")
    if bot:
        bot.stop()
    sys.exit(0)

def run_bot_cycle():
    """Fonction wrapper pour le cycle de trading (appelée par le scheduler)"""
    if bot and bot.running:
        bot.run_trading_cycle()

def main():
    """Fonction principale"""
    global bot
    
    try:
        # Créer et démarrer le bot
        bot = TradingBot()
        bot.start()
        
        # Configurer le gestionnaire de signal pour Ctrl+C
        signal.signal(signal.SIGINT, signal_handler)
        
        # Programmer l'exécution toutes les 15 minutes
        # NOTE: Pour tester, vous pouvez utiliser schedule.every(1).minutes ou .seconds
        interval_minutes = 15
        
        if config.TIMEFRAME == "M1":
            interval_minutes = 1
        elif config.TIMEFRAME == "M5":
            interval_minutes = 5
        elif config.TIMEFRAME == "M15":
            interval_minutes = 15
        elif config.TIMEFRAME == "M30":
            interval_minutes = 30
        elif config.TIMEFRAME == "H1":
            interval_minutes = 60
        elif config.TIMEFRAME == "H4":
            interval_minutes = 240
        
        schedule.every(interval_minutes).minutes.do(run_bot_cycle)
        
        print(f"⏰ Bot programmé pour s'exécuter toutes les {interval_minutes} minutes")
        print("💡 Pour tester immédiatement, vous pouvez modifier l'intervalle dans main.py")
        print("   Exemple: schedule.every(30).seconds.do(run_bot_cycle)")
        print("\n🔄 Exécution du premier cycle immédiatement...\n")
        
        # Exécuter immédiatement le premier cycle
        run_bot_cycle()
        
        print("\n⏳ En attente du prochain cycle...")
        print("   Appuyez sur Ctrl+C pour arrêter le bot\n")
        
        # Boucle principale du scheduler
        while True:
            schedule.run_pending()
            time.sleep(1)
            
    except KeyboardInterrupt:
        print("\n⚠️  Interruption clavier détectée")
        if bot:
            bot.stop()
    except Exception as e:
        print(f"❌ Erreur fatale: {str(e)}")
        import traceback
        traceback.print_exc()
        if bot:
            bot.stop()
        sys.exit(1)

if __name__ == "__main__":
    main()
