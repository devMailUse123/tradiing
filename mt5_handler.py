"""
Gestion de la connexion et des opérations MetaTrader 5
"""

import MetaTrader5 as mt5
import pandas as pd
from datetime import datetime
import config

class MT5Handler:
    """Classe pour gérer les interactions avec MetaTrader 5"""
    
    def __init__(self):
        """Initialise le handler MT5"""
        self.connected = False
        self.symbol_info = None
    
    def connect(self):
        """
        Se connecte à MetaTrader 5
        
        Returns:
            bool: True si connexion réussie, False sinon
        """
        try:
            # Initialiser MT5
            if not mt5.initialize():
                print(f"❌ Erreur d'initialisation MT5: {mt5.last_error()}")
                return False
            
            # Se connecter au compte
            authorized = mt5.login(
                login=config.MT5_LOGIN,
                password=config.MT5_PASSWORD,
                server=config.MT5_SERVER
            )
            
            if not authorized:
                print(f"❌ Échec de connexion MT5: {mt5.last_error()}")
                mt5.shutdown()
                return False
            
            # Vérifier que le symbole est disponible
            self.symbol_info = mt5.symbol_info(config.SYMBOL)
            if self.symbol_info is None:
                print(f"❌ Symbole {config.SYMBOL} non trouvé")
                mt5.shutdown()
                return False
            
            # Activer le symbole si nécessaire
            if not self.symbol_info.visible:
                if not mt5.symbol_select(config.SYMBOL, True):
                    print(f"❌ Impossible de sélectionner {config.SYMBOL}")
                    mt5.shutdown()
                    return False
            
            self.connected = True
            account_info = mt5.account_info()
            print(f"✓ Connecté à MT5 - Compte: {account_info.login}, Balance: {account_info.balance} {account_info.currency}")
            return True
            
        except Exception as e:
            print(f"❌ Erreur lors de la connexion MT5: {str(e)}")
            return False
    
    def disconnect(self):
        """Déconnecte de MetaTrader 5"""
        if self.connected:
            mt5.shutdown()
            self.connected = False
            print("✓ Déconnecté de MT5")
    
    def get_timeframe(self):
        """
        Convertit le timeframe string en constante MT5
        
        Returns:
            int: Constante MT5 du timeframe
        """
        timeframes = {
            "M1": mt5.TIMEFRAME_M1,
            "M5": mt5.TIMEFRAME_M5,
            "M15": mt5.TIMEFRAME_M15,
            "M30": mt5.TIMEFRAME_M30,
            "H1": mt5.TIMEFRAME_H1,
            "H4": mt5.TIMEFRAME_H4,
            "D1": mt5.TIMEFRAME_D1,
        }
        return timeframes.get(config.TIMEFRAME, mt5.TIMEFRAME_M15)
    
    def get_market_data(self):
        """
        Récupère les données de marché en temps réel
        
        Returns:
            tuple: (DataFrame pandas, str texte formaté) ou (None, None) en cas d'erreur
        """
        try:
            if not self.connected:
                print("❌ Non connecté à MT5")
                return None, None
            
            # Récupérer les bougies
            rates = mt5.copy_rates_from_pos(
                config.SYMBOL,
                self.get_timeframe(),
                0,
                config.CANDLES_COUNT
            )
            
            if rates is None or len(rates) == 0:
                print(f"❌ Impossible de récupérer les données pour {config.SYMBOL}")
                return None, None
            
            # Convertir en DataFrame
            df = pd.DataFrame(rates)
            df['time'] = pd.to_datetime(df['time'], unit='s')
            
            # Formater les données pour le texte
            formatted_text = self._format_market_data(df)
            
            print(f"✓ Données récupérées: {len(df)} bougies pour {config.SYMBOL}")
            return df, formatted_text
            
        except Exception as e:
            print(f"❌ Erreur lors de la récupération des données: {str(e)}")
            return None, None
    
    def _format_market_data(self, df):
        """
        Formate les données de marché en texte lisible pour ChatGPT
        
        Args:
            df: DataFrame pandas avec les données
            
        Returns:
            str: Texte formaté
        """
        # Dernière bougie
        last_candle = df.iloc[-1]
        
        # Calculs techniques de base
        sma_20 = df['close'].tail(20).mean()
        sma_50 = df['close'].tail(50).mean()
        
        # Prix actuel
        current_price = last_candle['close']
        
        # Variation récente
        price_5_candles_ago = df.iloc[-6]['close']
        variation = ((current_price - price_5_candles_ago) / price_5_candles_ago) * 100
        
        # Tick info
        tick = mt5.symbol_info_tick(config.SYMBOL)
        
        text = f"""Analyse de marché pour {config.SYMBOL} ({config.TIMEFRAME}):

Heure: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}

Prix actuel:
- Bid: {tick.bid:.5f}
- Ask: {tick.ask:.5f}
- Spread: {(tick.ask - tick.bid):.5f}

Dernière bougie (close: {last_candle['time']}):
- Open: {last_candle['open']:.5f}
- High: {last_candle['high']:.5f}
- Low: {last_candle['low']:.5f}
- Close: {last_candle['close']:.5f}
- Volume: {last_candle['tick_volume']}

Indicateurs techniques:
- SMA 20: {sma_20:.5f}
- SMA 50: {sma_50:.5f}
- Variation sur 5 bougies: {variation:+.2f}%

Dernières 10 bougies (Close):
{df[['time', 'close']].tail(10).to_string(index=False)}

Analyse demandée:
Basé sur ces données, que recommandez-vous comme action de trading ?
Répondez UNIQUEMENT avec l'une de ces trois options suivies d'une brève justification:
- BUY: [votre justification]
- SELL: [votre justification]
- HOLD: [votre justification]
"""
        return text
    
    def execute_order(self, action):
        """
        Exécute un ordre sur MT5
        
        Args:
            action (str): "BUY" ou "SELL"
            
        Returns:
            bool: True si ordre exécuté avec succès, False sinon
        """
        try:
            if not self.connected:
                print("❌ Non connecté à MT5")
                return False
            
            # Préparer la requête
            symbol = config.SYMBOL
            lot = config.VOLUME
            
            # Point du symbole (pour calculer SL/TP)
            point = self.symbol_info.point
            
            # Prix actuel
            tick = mt5.symbol_info_tick(symbol)
            if tick is None:
                print(f"❌ Impossible d'obtenir le tick pour {symbol}")
                return False
            
            # Définir le type d'ordre et les prix
            if action == "BUY":
                order_type = mt5.ORDER_TYPE_BUY
                price = tick.ask
                sl = price - config.STOP_LOSS_PIPS * 10 * point
                tp = price + config.TAKE_PROFIT_PIPS * 10 * point
            elif action == "SELL":
                order_type = mt5.ORDER_TYPE_SELL
                price = tick.bid
                sl = price + config.STOP_LOSS_PIPS * 10 * point
                tp = price - config.TAKE_PROFIT_PIPS * 10 * point
            else:
                print(f"❌ Action invalide: {action}")
                return False
            
            # Préparer la requête d'ordre
            request = {
                "action": mt5.TRADE_ACTION_DEAL,
                "symbol": symbol,
                "volume": lot,
                "type": order_type,
                "price": price,
                "sl": sl,
                "tp": tp,
                "deviation": 20,
                "magic": 234000,
                "comment": "AI Trading Bot",
                "type_time": mt5.ORDER_TIME_GTC,
                "type_filling": mt5.ORDER_FILLING_IOC,
            }
            
            # Envoyer l'ordre
            result = mt5.order_send(request)
            
            if result is None:
                print(f"❌ Échec de l'envoi de l'ordre: {mt5.last_error()}")
                return False
            
            if result.retcode != mt5.TRADE_RETCODE_DONE:
                print(f"❌ Ordre rejeté, retcode={result.retcode}, description={result.comment}")
                return False
            
            print(f"✓ Ordre {action} exécuté avec succès!")
            print(f"  - Ticket: {result.order}")
            print(f"  - Volume: {lot}")
            print(f"  - Prix: {price:.5f}")
            print(f"  - SL: {sl:.5f} ({config.STOP_LOSS_PIPS} pips)")
            print(f"  - TP: {tp:.5f} ({config.TAKE_PROFIT_PIPS} pips)")
            
            return True
            
        except Exception as e:
            print(f"❌ Erreur lors de l'exécution de l'ordre: {str(e)}")
            return False
