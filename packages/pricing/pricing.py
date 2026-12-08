def total(prices, discount_pct=0):
    subtotal = sum(prices)
    return round(subtotal * (100 - discount_pct) / 100, 2)
