def complex_function(title, version, *args, **kwargs):

  print(f"Title: {title}, Version: {version}")

  print(f"Args: {args}")

  print(f"Kwargs: {kwargs}")


complex_function(
    "Python Tutorial",
    3.10,
    "beginner",
    "advanced",
    author="Goga",
    year=2026,
)