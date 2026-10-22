const numbers = [2, 4, 6, 7, 9, 12];

const index = numbers
  .filter(num => num > 5)
  .findIndex(num => num % 3 === 0);

console.log("ინდექსი:", index);