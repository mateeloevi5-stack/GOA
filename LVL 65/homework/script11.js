const array1 = [2, 4, 6, 8, 10, 12];
const array2 = [5, 8, 10, 15, 20];

for (let i = 0; i < array1.length; i++) {
  for (let j = 0; j < array2.length; j++) {
    if (array1[i] === array2[j]) {
      console.log("საერთო ელემენტი:", array1[i]);
    }
  }
}