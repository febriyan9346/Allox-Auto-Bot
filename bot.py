import os
import sys
import time
import random
import requests
import pytz
import xml.etree.ElementTree as ET
from datetime import datetime
from colorama import Fore, Style, init
from eth_account import Account
from eth_account.messages import encode_defunct

os.system('clear' if os.name == 'posix' else 'cls')

import warnings
warnings.filterwarnings('ignore')

if not sys.warnoptions:
    os.environ["PYTHONWARNINGS"] = "ignore"

init(autoreset=True)

class AlloxBot:
    def __init__(self):
        self.headers = {
            "accept": "*/*",
            "accept-language": "en-US,en;q=0.9",
            "content-type": "application/json",
            "origin": "https://app.allox.ai",
            "priority": "u=1, i",
            "referer": "https://app.allox.ai/",
            "sec-ch-ua": '"Not:A-Brand";v="99", "Google Chrome";v="145", "Chromium";v="145"',
            "sec-ch-ua-mobile": "?0",
            "sec-ch-ua-platform": '"Windows"',
            "sec-fetch-dest": "empty",
            "sec-fetch-mode": "cors",
            "sec-fetch-site": "same-site",
            "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/145.0.0.0 Safari/537.36"
        }

    def get_wib_time(self):
        wib = pytz.timezone('Asia/Jakarta')
        return datetime.now(wib).strftime('%H:%M:%S')

    def print_banner(self):
        banner = f"""
{Fore.CYAN}ALLOX AUTO BOT{Style.RESET_ALL}
{Fore.WHITE}By: FEBRIYAN{Style.RESET_ALL}
{Fore.CYAN}============================================================{Style.RESET_ALL}
"""
        print(banner)

    def log(self, message, level="INFO"):
        time_str = self.get_wib_time()
        if level == "INFO":
            color = Fore.CYAN
            symbol = "[INFO]"
        elif level == "SUCCESS":
            color = Fore.GREEN
            symbol = "[SUCCESS]"
        elif level == "ERROR":
            color = Fore.RED
            symbol = "[ERROR]"
        elif level == "WARNING":
            color = Fore.YELLOW
            symbol = "[WARNING]"
        elif level == "CYCLE":
            color = Fore.MAGENTA
            symbol = "[CYCLE]"
        else:
            color = Fore.WHITE
            symbol = "[LOG]"
        print(f"[{time_str}] {color}{symbol} {message}{Style.RESET_ALL}")

    def show_menu(self):
        print(f"{Fore.CYAN}============================================================{Style.RESET_ALL}")
        print(f"{Fore.CYAN}Select Mode:{Style.RESET_ALL}")
        print(f"{Fore.GREEN}1. Run with proxy")
        print(f"2. Run without proxy{Style.RESET_ALL}")
        print(f"{Fore.CYAN}============================================================{Style.RESET_ALL}")
        while True:
            try:
                choice = input(f"{Fore.GREEN}Enter your choice (1/2): {Style.RESET_ALL}").strip()
                if choice in ['1', '2']:
                    return choice
                else:
                    print(f"{Fore.RED}Invalid choice! Please enter 1 or 2.{Style.RESET_ALL}")
            except KeyboardInterrupt:
                print(f"\n{Fore.RED}Program terminated by user.{Style.RESET_ALL}")
                exit(0)

    def countdown(self, seconds):
        for i in range(seconds, 0, -1):
            hours = i // 3600
            minutes = (i % 3600) // 60
            secs = i % 60
            print(f"\r[COUNTDOWN] Next cycle in: {hours:02d}:{minutes:02d}:{secs:02d} ", end="", flush=True)
            time.sleep(1)
        print("\r" + " " * 60 + "\r", end="", flush=True)

    def load_file(self, filename):
        try:
            with open(filename, 'r') as f:
                return [line.strip() for line in f if line.strip()]
        except FileNotFoundError:
            self.log(f"File {filename} not found!", "ERROR")
            return []

    def get_proxy_dict(self, proxy):
        if proxy:
            if not proxy.startswith('http'):
                proxy = f'http://{proxy}'
            return {"http": proxy, "https": proxy}
        return None

    def get_daily_prompts(self):
        prompts = []
        rss_feeds = [
            "https://cointelegraph.com/rss",
            "https://www.coindesk.com/arc/outboundfeeds/rss/",
            "https://decrypt.co/feed",
            "https://news.bitcoin.com/feed/"
        ]
        
        random.shuffle(rss_feeds)
        
        for feed in rss_feeds:
            if len(prompts) >= 20:
                break
            try:
                res = requests.get(feed, timeout=10)
                if res.status_code == 200:
                    root = ET.fromstring(res.text)
                    items = root.findall('./channel/item/title')
                    for item in items:
                        title = item.text.strip()
                        
                        question_styles = [
                            f"Can you explain this crypto news: {title}?",
                            f"What are your thoughts on this event: {title}?",
                            f"Summarize the impact of this: {title}",
                            f"Is this bullish or bearish for the market: {title}?",
                            f"Provide a brief analysis on this headline: {title}"
                        ]
                        
                        prompts.append(random.choice(question_styles))
                        
                        if len(prompts) >= 20:
                            break
            except Exception:
                continue
        
        fallback_topics = [
            "DeFi", "NFTs", "Web3 adoption", "Bitcoin halving", 
            "Ethereum smart contracts", "Layer 2 solutions", 
            "Crypto regulations", "AI integration in blockchain",
            "Solana ecosystem", "Zero-knowledge proofs"
        ]
        
        while len(prompts) < 20:
            topic = random.choice(fallback_topics)
            prompts.append(f"Tell me about the latest trend in {topic} part {len(prompts) + 1}")
            
        return prompts

    def process_account(self, pk, proxy, prompts, index, total):
        self.log(f"Account #{index}/{total}", "INFO")
        self.log(f"Proxy: {proxy if proxy else 'No Proxy'}", "INFO")
        
        try:
            account = Account.from_key(pk)
            address = account.address
            short_addr = f"{address[:6]}...{address[-4:]}"
            self.log(short_addr, "INFO")
            
            proxies = self.get_proxy_dict(proxy)
            session = requests.Session()
            session.headers.update(self.headers)
            if proxies:
                session.proxies.update(proxies)
            
            max_retries = 3
            nonce_data = None
            
            for attempt in range(max_retries):
                try:
                    res_nonce = session.get(f"https://api.allox.ai/auth/nonce/{address}", timeout=15)
                    if res_nonce.status_code == 429:
                        self.log(f"Rate limited (429). Retrying in 10s... ({attempt+1}/{max_retries})", "WARNING")
                        time.sleep(10)
                        continue
                    elif res_nonce.status_code != 200:
                        self.log(f"Failed to get nonce. Status: {res_nonce.status_code}", "ERROR")
                        return False
                    
                    nonce_data = res_nonce.json()
                    break
                except Exception as e:
                    self.log(f"Network error on nonce: {str(e)[:50]}... Retrying ({attempt+1}/{max_retries})", "WARNING")
                    time.sleep(5)
            
            if not nonce_data:
                self.log("Failed to get nonce after retries.", "ERROR")
                return False
                
            message_to_sign = nonce_data.get("message")
            signable_message = encode_defunct(text=message_to_sign)
            signed_message = Account.sign_message(signable_message, private_key=pk)
            time.sleep(2)
            
            token = None
            for attempt in range(max_retries):
                try:
                    res_verify = session.post(
                        "https://api.allox.ai/auth/verify",
                        json={"address": address, "signature": signed_message.signature.hex()},
                        timeout=15
                    )
                    
                    if res_verify.status_code == 429:
                        self.log(f"Rate limited on verify. Retrying in 10s... ({attempt+1}/{max_retries})", "WARNING")
                        time.sleep(10)
                        continue
                    elif res_verify.status_code not in [200, 201]:
                        self.log(f"Login failed from server: {res_verify.text}", "ERROR")
                        return False
                        
                    verify_data = res_verify.json()
                    token = verify_data.get("token")
                    break
                except Exception as e:
                    self.log(f"Network error on verify: {str(e)[:50]}... Retrying ({attempt+1}/{max_retries})", "WARNING")
                    time.sleep(5)
            
            if not token:
                self.log("Login failed: No token received or connection issues", "ERROR")
                return False
            
            time_str = self.get_wib_time()
            print(f"[{time_str}] {Fore.GREEN}[SUCCESS] Login successful!{Style.RESET_ALL}")
            
            auth_headers = session.headers.copy()
            auth_headers["authorization"] = f"Bearer {token}"
            
            for i, prompt in enumerate(prompts):
                self.log(f"You: {prompt}", "INFO")
                chat_payload = {"message": prompt}
                chat_success = False
                
                for attempt in range(max_retries):
                    try:
                        res_chat = session.post("https://api.allox.ai/chat/message", headers=auth_headers, json=chat_payload, timeout=30)
                        
                        if res_chat.status_code == 429:
                            self.log(f"Chat rate limited. Waiting 15s... ({attempt+1}/{max_retries})", "WARNING")
                            time.sleep(15)
                            continue
                        elif res_chat.status_code in [200, 201]:
                            chat_data = res_chat.json()
                            ai_reply = chat_data.get("message", "No response from AI").replace("\n", " | ")
                            self.log(f"AI: {ai_reply}", "INFO")
                            
                            points = chat_data.get("points", {}).get("earned", 0)
                            total_points = chat_data.get("points", {}).get("total", 0)
                            rate_limit = chat_data.get("rateLimit", {}).get("remaining", 0)
                            
                            time_str_chat = self.get_wib_time()
                            print(f"[{time_str_chat}] {Fore.GREEN}[SUCCESS] Chat {i+1}/20 Sent | +{points} Pts | Total: {total_points} | Limit: {rate_limit}{Style.RESET_ALL}")
                            
                            if rate_limit <= 0:
                                self.log("Daily chat limit reached for this account.", "WARNING")
                                return True
                                
                            chat_success = True
                            break
                        else:
                            self.log(f"Failed to send chat {i+1}. Status: {res_chat.status_code}", "ERROR")
                            break
                    except Exception as e:
                        self.log(f"Network error on chat {i+1}: {str(e)[:50]}... Retrying ({attempt+1}/{max_retries})", "WARNING")
                        time.sleep(5)
                
                if not chat_success:
                    self.log(f"Skipping remaining chats for this account due to persistent errors.", "ERROR")
                    break
                    
                time.sleep(random.randint(10, 20))
            
            return True
            
        except Exception as e:
            self.log(f"Unexpected error processing account: {str(e)}", "ERROR")
            return False

    def run(self):
        self.print_banner()
        choice = self.show_menu()
        
        use_proxy = choice == '1'
        if use_proxy:
            self.log("Running with proxy", "INFO")
        else:
            self.log("Running without proxy", "INFO")
        
        accounts = self.load_file('accounts.txt')
        all_proxies = self.load_file('proxy.txt') if use_proxy else []
        
        if not accounts:
            self.log("No accounts found in accounts.txt!", "ERROR")
            return
            
        self.log(f"Loaded {len(accounts)} accounts successfully", "INFO")
        print(f"\n{Fore.CYAN}============================================================{Style.RESET_ALL}\n")
        
        cycle = 1
        while True:
            self.log(f"Cycle #{cycle} Started", "CYCLE")
            print(f"{Fore.CYAN}------------------------------------------------------------{Style.RESET_ALL}")
            
            prompts = self.get_daily_prompts()
            success_count = 0
            total_accounts = len(accounts)
            
            for i, pk in enumerate(accounts):
                proxy = all_proxies[i % len(all_proxies)] if all_proxies else None
                is_success = self.process_account(pk, proxy, prompts, i + 1, total_accounts)
                if is_success:
                    success_count += 1
                    
                if i < total_accounts - 1:
                    print(f"{Fore.WHITE}............................................................{Style.RESET_ALL}")
                    time.sleep(5)
            
            print(f"{Fore.CYAN}------------------------------------------------------------{Style.RESET_ALL}")
            self.log(f"Cycle #{cycle} Complete | Success: {success_count}/{total_accounts}", "CYCLE")
            print(f"{Fore.CYAN}============================================================{Style.RESET_ALL}\n")
            
            cycle += 1
            self.countdown(86400)

if __name__ == "__main__":
    bot = AlloxBot()
    bot.run()
