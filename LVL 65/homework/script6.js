let password = "";
const correctPassword = "mySecurePassword123";

while (password !== correctPassword) {
  password = prompt("შეიყვანეთ პაროლი:");
}

console.log("პაროლი სწორია! სისტემაში შესული ხართ.");