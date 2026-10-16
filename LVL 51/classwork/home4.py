def my_function(regular, *args, **kwargs):

    print("Regular argument:", regular)
    print()

    print("*args:", args)
    print()

    print("**kwargs:", kwargs)
    print()

my_function(
    "გიორგი",
    "ნიკო",
    "ანა",
    role="py developer",
    city="თბილისი",
)
