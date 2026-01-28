def water_state(temparature):
    if temparature <= 0:
        return "Solid"
    elif temparature >= 100:
        return "Gas"
    elif 0 < temparature < 100:
        return "Liquid"
    return None
