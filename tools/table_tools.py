from pathlib import Path
from datetime import datetime
from uuid import uuid4
import pandas as pd
from core.paths import resolve_path, within_directory
from core.safety import assert_public_safe_columns

def load_table(path: Path) -> pd.DataFrame:
    suffix = path.suffix.lower()
    if suffix == ".csv":
        return pd.read_csv(path)
    if suffix in [".xlsx", ".xls"]:
        return pd.read_excel(path)
    raise ValueError(f"Unsupported table file type: {suffix}")

def normalize_key(series):
    return series.astype(str).str.strip().str.lower()

def compare_tables(config: dict, old_file: str | None, new_file: str | None, key: str | None) -> str:
    if not old_file or not new_file or not key:
        return "Missing required inputs. Use --old old.csv --new new.csv --key sku"

    inbox = resolve_path(config["paths"]["inbox_dir"])
    reports = resolve_path(config["paths"]["reports_dir"])
    reports.mkdir(parents=True, exist_ok=True)

    old_path = within_directory(inbox, old_file)
    new_path = within_directory(inbox, new_file)

    if not old_path.exists():
        return f"Old file not found in inbox: {old_file}"
    if not new_path.exists():
        return f"New file not found in inbox: {new_file}"

    old = load_table(old_path)
    new = load_table(new_path)

    if key not in old.columns or key not in new.columns:
        return f"Key column '{key}' must exist in both files. Old columns={list(old.columns)} New columns={list(new.columns)}"

    old["_openpip_key"] = normalize_key(old[key])
    new["_openpip_key"] = normalize_key(new[key])

    old_keys = set(old["_openpip_key"])
    new_keys = set(new["_openpip_key"])

    added = new[new["_openpip_key"].isin(new_keys - old_keys)].copy()
    removed = old[old["_openpip_key"].isin(old_keys - new_keys)].copy()
    shared = new[new["_openpip_key"].isin(old_keys & new_keys)].copy()

    stamp = datetime.now().strftime("%Y%m%d_%H%M%S") + "_" + uuid4().hex[:8]
    added_path = reports / f"{stamp}_added_rows.csv"
    removed_path = reports / f"{stamp}_removed_rows.csv"
    shared_path = reports / f"{stamp}_shared_rows.csv"

    added.to_csv(added_path, index=False)
    removed.to_csv(removed_path, index=False)
    shared.to_csv(shared_path, index=False)

    public_safe, private_cols = assert_public_safe_columns(list(new.columns))

    summary = [
        "# Table comparison complete",
        "",
        f"Old file: {old_file}",
        f"New file: {new_file}",
        f"Key column: {key}",
        "",
        f"Old rows: {len(old)}",
        f"New rows: {len(new)}",
        f"Added rows: {len(added)}",
        f"Removed rows: {len(removed)}",
        f"Shared rows: {len(shared)}",
        "",
        "Output files:",
        f"- {added_path}",
        f"- {removed_path}",
        f"- {shared_path}",
        "",
    ]

    if not public_safe:
        summary.extend([
            "PRIVATE DATA WARNING:",
            f"The new file appears to contain private/internal columns: {private_cols}",
            "Do not publish these output files without creating a public-safe export.",
            "",
        ])

    return "\n".join(summary)
