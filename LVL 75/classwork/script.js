// 1) ახსენით ფუნქციის სინტაქსი ჯავასკრიპტში (function keyword-ით შექმნილი ფუნქციის).

// 2) შექმენით ფუნქცია, რომელიც არგუმენტად მიიღებს ფარენგეიტში და დააბრუნებს მას გრადუსებში გადაყვანილს.

// 3) შექმენით ფუნქცია, რომელიც მიიღებს მომხმარებლის სახელს, მისამართს და მეილს. (პარამეტრებს გაუწერეთ default მნიშვნელობები). თქვენი დავალებაა წინადადების სახით დააბრუნოთ იგი ფუნქციაში. შექმენით ცვლადი userData1 და userData2, ორივეში შეინახეთ ორი სხვადასხვა მომხმარებლის მონაცემები ფუნქციის სახით, ბოლოს კი ეს ცვლადები კონსოლში გამოიტანეთ.


// // 1)
// function ფუნქციის სახელი(პარამეტრი){
//     console.log("რისი გამოტანაც გვინდა")
// }

// ფუნქციის_სახელი(პარამეტრის სახელი)


// 2)
function FtoC(celcius){
    console.log((celcius * 1.8) + 32)
}

FtoC(50)


// 3
function createUserInfo(name, address, email){
    return `მომხმარებელი ${name} , საცხოვრებელი მისამართი ${address} , ელფოსტა ${email}`
}

const userData1 = createUserInfo("mate", "tbilisi", "afdshjbfbhjads@gmail.com")
const userData2 = createUserInfo("mate1", "tbilisi1", "hdfhghadfghugu@gmail.com")

console.log(userData1)
console.log(userData2)