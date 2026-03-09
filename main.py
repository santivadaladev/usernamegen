import random

adjectives = ["Dark", "Silent", "Crazy", "Cyber", "Ghost"]
nouns = ["Ninja", "Hacker", "Wolf", "Samurai", "Shadow"]

username = random.choice(adjectives) + random.choice(nouns) + str(random.randint(1,999))

print("Username:", username)
