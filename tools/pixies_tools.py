from core.safety import public_safety_note

def pixies_private_public_rules() -> str:
    return f'''
Pixie's Pantry private/public data rule:

Internal owner files may contain:
- supplier cost
- distributor cost
- margin
- profit
- internal wholesale math
- vendor notes

Public/customer files may contain:
- product name
- brand
- SKU if safe
- description
- image URL
- retail price
- public sale price
- category
- badges
- compatibility notes

{public_safety_note()}
'''.strip()
