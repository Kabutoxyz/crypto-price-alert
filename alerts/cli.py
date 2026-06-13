#!/usr/bin/env python3
import click, json, os
from rich.console import Console
from .monitor import PriceMonitor
console = Console()
ALERTS_FILE = os.path.expanduser('~/.price-alerts.json')

def load_alerts():
    if os.path.exists(ALERTS_FILE):
        with open(ALERTS_FILE) as f: return json.load(f)
    return []

def save_alerts(alerts):
    with open(ALERTS_FILE, 'w') as f: json.dump(alerts, f, indent=2)

@click.group()
def main():
    '''Set price alerts for crypto.'''
    pass

@main.command()
@click.argument('coin')
@click.option('--above', '-a', type=float)
@click.option('--below', '-b', type=float)
def add(coin, above, below):
    '''Add a price alert.'''
    alerts = load_alerts()
    alerts.append({'coin': coin.lower(), 'above': above, 'below': below, 'triggered': False})
    save_alerts(alerts)
    console.print(f'Alert set: {coin}')

@main.command()
def check():
    '''Check alerts against current prices.'''
    m = PriceMonitor()
    alerts = load_alerts()
    for a in alerts:
        if a.get('triggered'): continue
        price = m.get_price(a['coin'])
        if a.get('above') and price >= a['above']:
            console.print(f'ALERT: {a["coin"].upper()} ${price:,.2f} (above ${a["above"]:,.2f})')
            a['triggered'] = True
        elif a.get('below') and price <= a['below']:
            console.print(f'ALERT: {a["coin"].upper()} ${price:,.2f} (below ${a["below"]:,.2f})')
            a['triggered'] = True
    save_alerts(alerts)

if __name__ == '__main__': main()
