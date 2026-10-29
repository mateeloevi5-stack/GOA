football_players = {'დათო', 'ნიკა', 'ლუკა', 'ლიკა'}
basketball_players = {'ანი', 'ლუკა', 'მარიამი', 'ნიკა'}

all_players = football_players.union(basketball_players)

total_unique_students = len(all_players)

print(f"ყველა უნიკალური მოსწავლე: {all_players}")
print(f"სულ უნიკალური მოსწავლე დადის სპორტზე: {total_unique_students}")