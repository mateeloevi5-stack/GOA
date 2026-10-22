const numbers = [10, 14, 18, 22, 25];
let i = 0;

while (i < numbers.length) {
  let remainder = numbers[i] % 3;
  console.log(`რიცხვი: ${numbers[i]}, ნაშთი 3-ზე გაყოფისას: ${remainder}`);
  i++;
}