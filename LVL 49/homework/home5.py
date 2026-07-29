usernames = [input(f"შეიყვანეთ მე-{i+1} მომხმარებლის სახელი: ") for i in range(5)]
greet_users = list(map(lambda name: f"Welcome {name}", usernames))
print(greet_users)