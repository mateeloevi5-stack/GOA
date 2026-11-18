const numbers = [-5, -2, 0, 1, 2, 3, 4];
const positives = numbers.filter((x) => x > 0);
const squares = positives.map((x) => x ** 2);
const totalSum = squares.reduce((accumulator, current) => accumulator + current);
console.log(totalSum);