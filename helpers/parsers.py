def parse(user_input):
    """Extract values split by comma
    and return 2 values via dictionary"""
    parts=user_input.split(" ")
    lower_bound=int(parts[0])
    upper_bound=int(parts[1])
    return {"lower_bound":lower_bound,"upper_bound":upper_bound}