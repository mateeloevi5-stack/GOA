usernames = [input(f"შეიყვანეთ მე-{i+1} მომხმარებლის სახელი: ") for i in range(5)]
filtered_users = list(filter(lambda name: len(name) > 5, usernames))
print(filtered_users)