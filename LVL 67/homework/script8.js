let names = ["John", "Mary", "Jane", "STOP", "Patrick"];

for (let i = 0; i < names.length; i++) {
  if (names[i] === "STOP") {
    break;
  }
  console.log(names[i]);
}