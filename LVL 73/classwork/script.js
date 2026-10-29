// 1) კომენტარის სახით ახსენით რა არის accumulator და currentValue. მოიყვანეთ მაგალითი.

// 2) შექმენით რიცხვების მასივი. (მინიმუმ 5 ელემენტისგან შემდგარი).
// გამოიყენეთ reduce, რომ გაიგოთ ყველა რიცხვის ერთმანეთის ხარისხში აყვანით რა პასუხი დაბრუნდება.

// 1) 
// accumulator -> არის ამთვლელი 0 დან x მდე რომელიც ხდება ნამრავლის ან რომელიმე მოცემული ქმედების პირველი რიცხვი
// currentValue -> არის უკვე პასუხი ჩვენი მოქმედების რამდენი ელემეტნიცაა მასივში იმდენჯერ მოხდება მოქმედება 
// ორივეს მოქმედება ხდება შედეგნაირად

// const numss = [2, 3, 4, 5, 6];
// accumulator დაიწყებს მოქმედების გაკეთებას მითითებული რიცხვიდან
// const num = num.reduce((lika1, lika2) => {
//     return lika1 + lika2
// })


// 2) 
const numbers = [2, 3, 4, 5, 6];
const nums = numbers.reduce((accumulator, currentValue) => {
    return accumulator ** currentValue
})

console.log(nums)



// 3)
// შექმენით რიცხვების მასივი (მინიმუმ 5 ელემენტისგან შემდგარი)
// გამოიყენეთ reduce, რომ გაიგოთ ამ რიცხევის სხვაობა.

// const numbers = [1, 2, 3, 4, 5]
// const nums = numbers.reduce((accumulator, currentValue) =>{
//     return accumulator - currentValue
// })

// console.log(nums)
