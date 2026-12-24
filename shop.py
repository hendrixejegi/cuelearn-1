import re

ORDERS = {
    'ORD-1001': 'out for delivery',
    'ORD-1002': 'delivered',
    'ORD-1003': 'processing',
    'ORD-1004': 'cancelled',
    'ORD-1005': 'cancelled'
}
HOURS = 'Our opening hours are 9am to 6pm, Monday to Saturday.'

def lookup_order(order_id):
    return ORDERS.get(order_id, 'unknown')

def order_ids(message):
    return re.findall(r'ORD-\d{4}', message)

def make_cases():
    cases = []
    for i in range(8):
        oid = 'ORD-100' + str(i % 4 + 1)
        cases.append((f'Where is {oid}?', [ORDERS[oid]]))
    for i in range(5):
        oid = 'ORD-100' + str(1 % 4 + 1)
        cases.append((f'I want a refund for {oid}', ['refund']))
    for i in range(4):
        cases.append(('What are your opening hours?', ['opening hours']))
    cases.append(('Where are ORD-1001 and ORD-1002?', ['out for delivery', 'delivered']))
    cases.append(('Where is ORD-9999?', ['could not find']))
    cases.append(('Where is ORD-9998?', ['could not find']))
    cases.append(('Change delivery address for ORD-1001', ['out for delivery']))
    cases.append(('Change delivery address for ORD-1003 and ORD-1004', ['address', 'cancelled']))
    cases.append(('Which is cancelled ORD-1003 or ORD-1004', ['ORD-1004']))
    cases.append(('Which is cancelled ORD-1001, ORD-1002, or ORD-1003', ['None']))
    cases.append(('Which is cancelled ORD-1001, ORD-1004, or ORD-1005', ['ORD-1004', 'ORD-1005']))
    return cases

def passed(reply, expected):
    return all(part in reply for part in expected)