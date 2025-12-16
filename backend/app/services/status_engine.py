
def status(fc, target, buffer=0.5):
    if fc <= 0: return "Stock Out"
    if fc < target-buffer: return "Stock Low"
    if fc <= target+buffer: return "Within Limit"
    return "Excess Stock"
