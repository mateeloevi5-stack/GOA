const nums = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10];
const evens = nums.filter((x) => x % 2 === 0);
const multiplied = evens.map((x) => x * 3);
const totalSum = multiplied.reduce((accumulator, current) => accumulator + current);
console.log(totalSum);