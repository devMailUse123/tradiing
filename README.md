# Bot de Trading Automatisé avec IA (MetaTrader 5 + ChatGPT)

## 📋 Description

Ce bot de trading automatisé utilise l'intelligence artificielle (ChatGPT) pour analyser les données de marché en temps réel depuis MetaTrader 5 et prendre des décisions de trading automatiques.

## 🎯 Fonctionnalités

- ✅ Connexion automatique à MetaTrader 5
- ✅ Récupération des données de marché en temps réel (EUR/USD M15 par défaut)
- ✅ Formatage et analyse des données via ChatGPT
- ✅ Décisions de trading automatiques (BUY/SELL/HOLD)
- ✅ Exécution automatique des ordres avec Stop Loss et Take Profit
- ✅ Scheduler pour répéter l'analyse toutes les 15 minutes
- ✅ Logs détaillés de chaque étape
- ✅ Gestion d'erreurs robuste
- ✅ Configuration via fichier .env

## 📦 Prérequis

- Python 3.8 ou supérieur
- Un compte MetaTrader 5 actif
- Une clé API OpenAI
- MetaTrader 5 installé et configuré

## 🚀 Installation

### 1. Cloner ou télécharger le projet

```bash
cd /home/absolue/make-some-millions
```

### 2. Installer les dépendances

```bash
pip install -r requirements.txt
```

Ou manuellement :

```bash
pip install MetaTrader5>=5.0.45
pip install openai>=1.3.0
pip install python-dotenv>=1.0.0
pip install pandas>=2.0.0
pip install schedule>=1.2.0
```

### 3. Configuration

1. Copiez le fichier `.env.example` en `.env`:

```bash
cp .env.example .env
```

2. Éditez le fichier `.env` avec vos informations:

```env
# Configuration OpenAI
OPENAI_API_KEY=sk-votre-clé-api-openai

# Configuration MetaTrader 5
MT5_LOGIN=12345678
MT5_PASSWORD=votre_mot_de_passe
MT5_SERVER=nom-du-serveur-mt5

# Paramètres de trading
SYMBOL=EURUSD
TIMEFRAME=M15
VOLUME=0.1
STOP_LOSS_PIPS=30
TAKE_PROFIT_PIPS=60
```

**Comment obtenir vos informations MT5:**
- `MT5_LOGIN`: Votre numéro de compte MT5
- `MT5_PASSWORD`: Votre mot de passe MT5
- `MT5_SERVER`: Le nom du serveur (visible dans MT5, ex: "ICMarkets-Demo" ou "XM-Real")

**Comment obtenir votre clé OpenAI:**
- Créez un compte sur https://platform.openai.com/
- Allez dans "API Keys"
- Créez une nouvelle clé API
- Ajoutez des crédits à votre compte

### 4. Test de connexion

Avant de lancer le bot, assurez-vous que MetaTrader 5 est ouvert et connecté.

## ▶️ Utilisation

### Lancer le bot

```bash
python main.py
```

### Sortie attendue

Le bot va :
1. Se connecter à MT5
2. Valider la configuration
3. Exécuter un premier cycle de trading immédiatement
4. Répéter l'analyse toutes les 15 minutes (configurable)

### Arrêter le bot

Appuyez sur `Ctrl+C` pour arrêter proprement le bot.

## 📁 Structure du projet

```
make-some-millions/
│
├── main.py                 # Point d'entrée principal
├── trading_bot.py          # Logique principale du bot
├── mt5_handler.py          # Gestion de MetaTrader 5
├── ai_analyzer.py          # Analyse via ChatGPT
├── config.py               # Gestion de la configuration
│
├── .env                    # Configuration (à créer, NE PAS PARTAGER)
├── .env.example            # Exemple de configuration
├── .gitignore              # Fichiers à ignorer par git
├── requirements.txt        # Dépendances Python
└── README.md               # Documentation
```

## 🔧 Personnalisation

### Changer l'intervalle d'exécution

Dans `main.py`, modifiez la ligne:

```python
schedule.every(15).minutes.do(run_bot_cycle)
```

Pour tester plus rapidement:

```python
schedule.every(30).seconds.do(run_bot_cycle)  # Toutes les 30 secondes
schedule.every(1).minutes.do(run_bot_cycle)   # Toutes les 1 minute
```

### Changer le symbole ou timeframe

Modifiez le fichier `.env`:

```env
SYMBOL=GBPUSD      # Paire de devises
TIMEFRAME=H1       # Timeframe (M1, M5, M15, M30, H1, H4, D1)
```

### Ajuster le risque

Dans `.env`:

```env
VOLUME=0.01              # Volume par ordre (en lots)
STOP_LOSS_PIPS=50        # Stop Loss en pips
TAKE_PROFIT_PIPS=100     # Take Profit en pips
```

## ⚠️ Avertissements

**IMPORTANT - À LIRE AVANT UTILISATION:**

1. **Risque de perte financière**: Le trading forex comporte des risques élevés. N'utilisez que l'argent que vous pouvez vous permettre de perdre.

2. **Compte démo d'abord**: Testez TOUJOURS le bot sur un compte démo avant de l'utiliser sur un compte réel.

3. **Surveillance requise**: Ne laissez pas le bot fonctionner sans surveillance. Vérifiez régulièrement son comportement.

4. **Pas de garantie**: Les performances passées ne garantissent pas les résultats futurs. L'IA peut se tromper.

5. **Coûts API**: Chaque appel à ChatGPT a un coût. Surveillez votre utilisation sur platform.openai.com.

6. **Connexion internet**: Une connexion stable est requise. Une déconnexion peut causer des problèmes.

## 🐛 Dépannage

### Erreur: "MT5 not found"

- Assurez-vous que MetaTrader 5 est installé
- Vérifiez que MT5 est ouvert et connecté

### Erreur: "Symbol not found"

- Vérifiez que le symbole existe sur votre broker (certains utilisent EURUSD, d'autres EUR/USD)
- Activez le symbole dans Market Watch de MT5

### Erreur: "OpenAI API error"

- Vérifiez que votre clé API est valide
- Vérifiez que vous avez des crédits sur votre compte OpenAI
- Vérifiez votre connexion internet

### Ordre refusé

- Vérifiez que le marché est ouvert
- Vérifiez que vous avez assez de marge
- Réduisez le volume si nécessaire

## 📊 Logs et monitoring

Le bot affiche des logs détaillés:
- ✓ : Opération réussie
- ❌ : Erreur
- ⚠️ : Avertissement
- 📊 : Information de trading
- 🤖 : Réponse de l'IA

## 🔒 Sécurité

- Ne partagez JAMAIS votre fichier `.env`
- Ne commitez JAMAIS vos clés API dans git
- Utilisez des mots de passe forts
- Activez l'authentification à deux facteurs sur OpenAI

## 📝 License

Ce projet est fourni à des fins éducatives uniquement. Utilisez-le à vos propres risques.

## 🤝 Support

Pour toute question ou problème:
1. Vérifiez d'abord la section Dépannage
2. Relisez attentivement la documentation
3. Testez sur un compte démo

---

**Disclaimer**: Ce bot est un outil éducatif. L'auteur n'est pas responsable des pertes financières. Tradez de manière responsable.
