const matrix = [
  [1, 2, 3],
  [4, 5, 6],
  [7, 8, 9]
];

let totalSum = 0;

for (let i = 0; i < matrix.length; i++) {
  for (let j = 0; j < matrix[i].length; j++) {
    totalSum += matrix[i][j];
  }
}

console.log("მატრიცის ელემენტების ჯამი არის:", totalSum);