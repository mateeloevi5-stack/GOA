const checkAge = (age) => {
    return age >= 18 ? "You're an adult" : "You are not an adult";
};

const countCharacters = (text) => text.length;

const sumOfArray = (numbers) => numbers.reduce((acc, curr) => acc + curr, 0);

const square = (number) => number ** 2;

const calculate = (a = 2, b = 2, c = 1) => (a ** b) * c;


console.log(checkAge(20));
console.log(countCharacters("JavaScript"));
console.log(sumOfArray([10, 20, 30]));
console.log(square(5));
console.log(calculate(3, 2, 4));
console.log(calculate());