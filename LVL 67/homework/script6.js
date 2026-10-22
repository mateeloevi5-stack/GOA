for (let i = 1; i <= 10; i++) {
  if (i === 6) {
    break;
  }
  console.log(i);
}

let numbers = [5, 12, 8, 130, 44];

for (let i = 0; i < numbers.length; i++) {
  if (numbers[i] > 100) {
    console.log("პირველი რიცხვი, რომელიც 100-ზე მეტია:", numbers[i]);
    break;
  }
}