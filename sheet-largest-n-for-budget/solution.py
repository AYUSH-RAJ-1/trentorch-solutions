def largest_n(growth: str, budget: int) -> int:
    """Return the largest n whose cost is at most budget, or 0 if none."""
    # TODO: write your solution here
    import math
    if growth == "n":
        return budget
    elif growth == "n^2":
        return int(math.isqrt(budget))
    elif growth == "2^n":
        if budget < 2:
            return 0
        return budget.bit_length()-1
    elif growth == "n^3":
        def valid(n):
            return n ** 3 <= budget
    elif growth == "n log n":
        def valid(n):
            return n * (n.bit_length()-1) <= budget
    else:
        raise ValueError("Invalid growth class")

    if not valid(1):
        return 0

    low = 1
    high = 2

    while valid(high):
        low = high
        high *= 2

    while high-low>1:
        
        mid = (low + high) //2

        if valid(mid):
            low = mid
        else:
            high = mid 

    return low
