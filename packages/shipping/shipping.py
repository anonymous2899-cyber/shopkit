def shipping_cost(weight_kg):
    if weight_kg <= 0:
        raise ValueError("weight must be positive")
    return 5 if weight_kg <= 2 else 5 + 3 * (weight_kg - 2)
