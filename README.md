# 🤖 Allox Auto Bot

Automated bot for [Allox AI](https://app.allox.ai) — auto login, chat, and point farming using Ethereum wallet private keys.

---

## ✨ Features

- 🔐 Auto login with wallet signature (no password needed)
- 💬 Auto send 20 chat messages per account per cycle
- 📰 Fetches real crypto news from CointelegraphRSS as prompts
- 🌐 Proxy support (HTTP/HTTPS)
- 🔁 Auto cycle every 24 hours
- 📊 Live point tracking per message
- 🎨 Colorful terminal output with timestamps (WIB/UTC+7)

---

## 📋 Requirements

- Python 3.8+
- pip packages (see below)

---

## ⚙️ Installation

```bash
git clone https://github.com/febriyan9346/Allox-Auto-Bot.git
cd Allox-Auto-Bot
pip install -r requirements.txt
```

### Required packages:

```bash
pip install requests pytz colorama eth-account
```

Or create a `requirements.txt`:

```
requests
pytz
colorama
eth-account
```

---

## 📁 File Setup

### `accounts.txt`
Add your wallet private keys, one per line:
```
0xYOUR_PRIVATE_KEY_1
0xYOUR_PRIVATE_KEY_2
```

> ⚠️ **Never share your private keys with anyone!**

### `proxy.txt` *(optional)*
Add proxies, one per line:
```
http://user:pass@ip:port
ip:port
```

---

## 🚀 Usage

```bash
python bot.py
```

Then select your mode:
```
1. Run with proxy
2. Run without proxy
```

---

## 🔄 How It Works

1. Loads accounts from `accounts.txt`
2. Fetches crypto news headlines to use as chat prompts
3. For each account:
   - Gets a nonce from the Allox API
   - Signs the message using the wallet private key
   - Authenticates and gets a Bearer token
   - Sends 20 chat messages earning points
4. Waits 24 hours and repeats

---

## 📸 Example Output

```
[12:00:01] [INFO] Account #1/3
[12:00:01] [INFO] Proxy: No Proxy
[12:00:01] [INFO] 0xAbC1...d2eF
[12:00:03] [SUCCESS] Login successful!
[12:00:05] [INFO] You: Can you explain this crypto news: Bitcoin hits new ATH?
[12:00:08] [INFO] AI: Bitcoin has reached a new all-time high...
[12:00:08] [SUCCESS] Chat 1/20 Sent | +10 Pts | Total: 150 | Limit: 19
```

---

## ⚠️ Disclaimer

This bot is for **educational purposes only**. Use at your own risk. The author is not responsible for any account bans or losses resulting from the use of this tool. Always comply with the terms of service of the platform you are interacting with.

---

## 👨‍💻 Author

**FEBRIYAN**  
GitHub: [@febriyan9346](https://github.com/febriyan9346)

---

## 💰 Support Us with Cryptocurrency

You can make a contribution using any of the following blockchain networks:

| Network | Wallet Address |
|---------|----------------|
| **EVM** | `0x216e9b3a5428543c31e659eb8fea3b4bf770bdfd` |
| **TON** | `UQCEzXLDalfKKySAHuCtBZBARCYnMc0QsTYwN4qda3fE6tto` |
| **SOL** | `9XgbPg8fndBquuYXkGpNYKHHhymdmVhmF6nMkPxhXTki` |
| **SUI** | `0x8c3632ddd46c984571bf28f784f7c7aeca3b8371f146c4024f01add025f993bf` |
