
def compute_pab(rows):
    rows.sort(key=lambda x: x["month"])
    prev = None
    for r in rows:
        r["pab"] = r["inventory_qty"] if prev is None else prev + r["receipts_qty"] + r["open_po_qty"] - r["lp_qty"]
        prev = r["pab"]
    return rows
