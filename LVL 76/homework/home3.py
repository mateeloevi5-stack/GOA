def analyze_point(point):
    match point:
        case (0, 0):
            return "საწყისი წერტილი (Origin)"
        case (0, y):
            return "მდებარეობს Y ღერძზე"
        case (x, 0):
            return "მდებარეობს X ღერძზე"
        case (x, y):
            return f"წერტილი ({x}, {y}) სიბრტყეზეა"

print(analyze_point((90, 70)))