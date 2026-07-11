import random

def generate_traffic():

    return {
        "North": random.randint(0, 20),
        "South": random.randint(0, 20),
        "East": random.randint(0, 20),
        "West": random.randint(0, 20)
    }