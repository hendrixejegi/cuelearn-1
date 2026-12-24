from shop import HOURS, lookup_order, order_ids

CLASSIFY_TOKENS = 60
DRAFT_TOKENS = 140
AGENT_BASE_TOKENS = 150
AGENT_STEP_TOKENS = 70

def classify(message):
    text = message.lower()
    if 'refund' in text:
        return 'refund'
    if 'where' in text:
        return 'delivery'
    if 'address' in text:
        return 'address'
    if 'which' in text:
        return 'which'
    return 'other'

def draft(kind, oid, status):
    if kind == 'other':
        return HOURS
    if kind == 'which':
        if status == 'cancelled':
            return 'The cancelled order is ' + oid + '.'
        return 'None of the orders were cancelled.'
    if status == 'unknown':
        return 'We could not find order ' + oid + '.'
    if kind == 'refund':
        return 'We have started a refund for ' + oid + '.'
    if kind == 'address' and status == 'processing':
        return 'Delivery address changed for ' + oid + '.'
    return 'Your order ' + oid + ' is ' + status + '.'

def run_workflow(message):
    observations = {}
    ids = order_ids(message)
    kind = classify(message)
    steps = 1
    if kind == 'other':
        return {'reply': draft(kind, '', ''), 'steps': steps + 1, 'tokens': CLASSIFY_TOKENS + DRAFT_TOKENS}

    for oid in ids:
        observations[oid] = lookup_order(oid)
        steps += 1

    if kind == 'which':
        cancelled = [oid for oid in ids if observations[oid] == 'cancelled']
        if cancelled:
            reply = 'The cancelled order is ' + ', '.join(cancelled) + '.'
        else:
            reply = 'None of the orders were cancelled.'
    else:
        reply = ' '.join(draft(kind, oid, observations[oid]) for oid in ids)

    return {'reply': reply, 'steps': steps + 1, 'tokens': CLASSIFY_TOKENS + (DRAFT_TOKENS * len(observations))}

def agent_model(message, observations):
    kind = classify(message)
    ids = order_ids(message)
    if kind == 'other':
        return {'answer': HOURS}
    for oid in ids:
        if oid not in observations:
            return {'tool': 'lookup_order', 'order_id': oid}
    return {'answer': ' '.join(draft(kind, oid, observations[oid]) for oid in ids)}

def run_agent(message, max_steps=6):
    observations = {}
    steps = tokens = 0
    for _ in range(max_steps):
        action = agent_model(message, observations)
        steps += 1
        tokens += AGENT_BASE_TOKENS + AGENT_STEP_TOKENS * len(observations)
        if 'answer' in action:
            return {'reply': action['answer'], 'steps': steps, 'tokens': tokens}
        observations[action['order_id']] = lookup_order(action['order_id'])
        steps += 1
    return {'reply': 'Stopped: step limit reached', 'steps': steps, 'tokens': tokens}
