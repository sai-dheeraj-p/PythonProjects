import random

earth_facts = [
    "Earth is the third planet from the Sun.",
    "About 71% of Earth's surface is covered in water.",
    "Earth has seven continents.",
    "The Pacific Ocean is the largest ocean.",
    "Earth is approximately 4.5 billion years old.",
    "Antarctica is the coldest continent.",
    "Earth is not a perfect sphere."
]


def random_fact():
    print("\nDid you know?")
    print(random.choice(earth_facts))

if __name__ == '__main__':
    random_fact()