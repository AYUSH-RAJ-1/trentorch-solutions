def count_divisor_steps(n: int) -> int:
    """Return how many times `count += 1` runs."""
    # TODO: write your solution here
    total = 0
    
    # skip the same quoteint 

    current = 1

    while current <= n:
        check = n // current
        largest = n // check

        step = largest - current  + 1
        # print('current: ',current,'step: ',step, "check: ", check )
        total += step * check
        # print(step)
        current += step
        
    return total
