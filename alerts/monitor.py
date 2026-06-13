import requests
class PriceMonitor:
    def __init__(self): self.session = requests.Session()
    def get_price(self, coin):
        try:
            return self.session.get(f'https://api.coingecko.com/api/v3/simple/price?ids={coin}&vs_currencies=usd', timeout=10).json().get(coin,{}).get('usd',0)
        except: return 0
