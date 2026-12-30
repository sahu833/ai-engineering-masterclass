def estimate_monthly_cost(
        users: int, 
        queries_per_user_per_day: int, 
        input_tokens: int, 
        output_tokens: int, 
        input_price_per_m: float, 
        output_price_per_m: float, 
        working_days: int = 22) -> float : 
    for name, values in locals().items(): 
        if not isinstance(values, (int, float)):
            raise TypeError(f"{name} must be an int or float")
        if values < 0:
            raise ValueError(f"{name} must be non-negative")
    input_cost = (input_tokens * input_price_per_m)/1000000
    output_cost = (output_tokens * output_price_per_m)/1000000
    total_cost_query = input_cost + output_cost
    total_queries_day = users * queries_per_user_per_day
    total_cost_day = total_cost_query * total_queries_day
    total_cost_month = total_cost_day * working_days
    return total_cost_month


if __name__ == "__main__": 
    queries_per_user_per_day = 20
    input_tokens = 3000
    output_tokens = 500 
    input_price_per_m = 3.0 
    output_price_per_m = 15.0
    SCENARIOS = {"pilot": 50, "department": 1000, "enterprise": 20000}
    for key, value in SCENARIOS.items():
        cost = estimate_monthly_cost(value,
                                     queries_per_user_per_day,input_tokens,
                                     output_tokens, input_price_per_m,
                                     output_price_per_m)
        print(f"{key:<12} ${cost:>12,.2f}")

    
    