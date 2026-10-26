class MathUtils:
    @staticmethod
    def is_even(number):
        return number % 2 == 0

    @staticmethod
    def factorial(n):
        if n < 0:
            raise ValueError("ფაქტორიალი უარყოფითი რიცხვისთვის არ განისაზღვრება")
        result = 1
        for i in range(2, n + 1):
            result *= i
        return result