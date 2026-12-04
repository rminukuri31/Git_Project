import csv
import sys
from pathlib import Path

BASE = Path(__file__).resolve().parent

def lookup(order_id):
    with (BASE / 'orders.csv').open(newline='', encoding='utf-8') as file:
        for order in csv.DictReader(file):
            if order['order_id'] == order_id:
                return order
    return None

if __name__ == '__main__':
    requested = sys.argv[1] if len(sys.argv) > 1 else 'ORD-1001'
    result = lookup(requested)
    print(f"{requested}: {result['status']}" if result else f'{requested}: not found')
