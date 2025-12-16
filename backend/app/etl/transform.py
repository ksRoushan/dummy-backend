
def normalize(rows):
    out = {}
    for r in rows:
        key = (r["material_id"], r["destination_name"], r["month"])
        out[key] = dict(
            material_id=r["material_id"],
            destination=r["destination_name"],
            month=r["month"],
            lp_qty=r.get("lp_quantity",0) or 0,
            inventory_qty=r.get("inventory_quantity",0) or 0,
            open_po_qty=r.get("purchase_order_quantity",0) or 0,
            receipts_qty=r.get("receipts_quantity",0) or 0,
        )
    return list(out.values())
