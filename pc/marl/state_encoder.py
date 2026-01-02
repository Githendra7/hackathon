def temp_to_level(temp):
    if temp < 35:
        return 0
    elif temp < 40:
        return 1
    else:
        return 2

def encode_state(robot1, robot2):
    return (
        temp_to_level(robot1["temperature"]),
        len(robot1["current_tasks"]),
        temp_to_level(robot2["temperature"]),
        len(robot2["current_tasks"])
    )
