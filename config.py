"""
Configuration du bot de trading
Charge les variables d'environnement depuis le fichier .env
"""

import os
from dotenv import load_dotenv

# Charger les variables d'environnement
load_dotenv()

# Configuration OpenAI
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

# Configuration MetaTrader 5
MT5_LOGIN = int(os.getenv("MT5_LOGIN", "0"))
MT5_PASSWORD = os.getenv("MT5_PASSWORD", "")
MT5_SERVER = os.getenv("MT5_SERVER", "")

# Paramètres de trading
SYMBOL = os.getenv("SYMBOL", "EURUSD")
TIMEFRAME = os.getenv("TIMEFRAME", "M15")
VOLUME = float(os.getenv("VOLUME", "0.1"))
STOP_LOSS_PIPS = int(os.getenv("STOP_LOSS_PIPS", "30"))
TAKE_PROFIT_PIPS = int(os.getenv("TAKE_PROFIT_PIPS", "60"))

# Nombre de bougies à récupérer pour l'analyse
CANDLES_COUNT = 50

def validate_config():
    """
    Valide que toutes les configurations nécessaires sont présentes
    
    Raises:
        ValueError: Si une configuration manquante ou invalide
    """
    if not OPENAI_API_KEY:
        raise ValueError("OPENAI_API_KEY manquante dans le fichier .env")
    
    if MT5_LOGIN == 0:
        raise ValueError("MT5_LOGIN manquant dans le fichier .env")
    
    if not MT5_PASSWORD:
        raise ValueError("MT5_PASSWORD manquant dans le fichier .env")
    
    if not MT5_SERVER:
        raise ValueError("MT5_SERVER manquant dans le fichier .env")
    
    print("✓ Configuration validée avec succès")
