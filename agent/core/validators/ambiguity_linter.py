
AMBIGUOUS = [
    'rápido','rapido','a veces','generalmente','aprox','aproximado',
    'similar','etc','etc.','debería','podría','ocasionalmente'
]

def lint_text(text: str):
    hits = [w for w in AMBIGUOUS if w.lower() in text.lower()]
    return sorted(set(hits))
