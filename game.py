import random




def generate_target():
    x = random.randint(1, 5)
    y = random.randint(1, 5)
    return x, y




def check_shot(target, guess_x, guess_y):
    if target == (guess_x, guess_y):
        return "hit"
    return "miss"




def is_valid_input(user_input):
    parts = user_input.strip().split()
    if len(parts) != 2:
        return False
    for part in parts:
        if not part.isdigit():
            return False
    x, y = int(parts[0]), int(parts[1])
    if x < 1 or x > 5 or y < 1 or y > 5:
        return False
    return True