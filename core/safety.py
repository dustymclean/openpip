PRIVATE_COLUMN_HINTS = [
    "cost",
    "supplier_cost",
    "distributor_cost",
    "internal_cost",
    "margin",
    "profit",
    "wholesale_cost",
    "medusa_price",
    "user_cost",
    "dusty_cost",
]

def looks_private_column(name: str) -> bool:
    low = str(name).strip().lower()
    return any(token in low for token in PRIVATE_COLUMN_HINTS)

def assert_public_safe_columns(columns: list[str]) -> tuple[bool, list[str]]:
    private = [c for c in columns if looks_private_column(c)]
    return (len(private) == 0, private)

def public_safety_note() -> str:
    return (
        "Public outputs must not expose internal cost, supplier cost, distributor cost, "
        "margin, profit, or private wholesale calculations. Keep internal owner files separate."
    )
