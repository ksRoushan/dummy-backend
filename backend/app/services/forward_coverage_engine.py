
def compute_fc(start, demands):
    if start <= 0: return 0.0
    rem, cov = start, 0.0
    for d in demands:
        if d == 0: cov += 1; continue
        if rem >= d: rem -= d; cov += 1
        else: cov += rem/d; break
    return round(min(cov,24),2)
