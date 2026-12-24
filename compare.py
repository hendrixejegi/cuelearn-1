from designs import run_agent, run_workflow
from shop import make_cases, passed

def evaluate(runner):
    cases = make_cases()
    results = [runner(message) for message, _ in cases]
    correct = sum(1 for r, (_, expected) in zip(results, cases) if passed(r['reply'], expected))
    return {'cases': len(cases), 'correct': correct, 'steps': sum(r['steps'] for r in results), 'tokens': sum(r['tokens'] for r in results)}

def table():
    rows = [('workflow', evaluate(run_workflow)), ('agent', evaluate(run_agent))]
    lines = ['design    cases  correct  steps  tokens']
    for name, r in rows:
        row = (name, r['cases'], r['correct'], r['steps'], r['tokens'])
        lines.append('{:<9} {:>5}  {:>7}  {:>5}  {:>6}'.format(*row))
    return lines

if __name__ == '__main__':
    print('\n'.join(table()))