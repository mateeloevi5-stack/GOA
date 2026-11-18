// 1) დაწერე function expression, რომელიც მიიღებს პროდუქტის რაოდენობასა და მის ფასს და დააბრუნებს საბოლოო ღირებულებას.

const calculateCost = function(quantity, price) {
    return quantity * price
}
console.log(calculateCost(3, 15))

// 2) დაწერე function expression, რომელიც მიიღებს პროდუქტის ამჟამინდელ ფასს და პროცენტს. შენი დავალებაა დააბრუნო ფასდაკლების შემდეგ რა ფასი ექნება პროდუქტს..

const calculateDiscount = function(price, discount) {
    return price - (price * discount / 100) 
}

console.log(calculateDiscount(200, 20))

// 3) შექმენი მთავარი ფუნქცია greeting, რომელიც მიიღებს firstName და lastName არგუმენტებს და დააბრუნებს მისალმებას.შენი დავალებაა დაწერო upperCase(word) ფუნქცია, რომელიც დაბრუნებულ პასუხს აიყვანს upeercase-ში.

const upperCase = function(word) {
    return word.toUpperCase()
}
const greeting = function(firstName, lastName) {
    const message = `hello ${firstName} ${lastName}`
    return upperCase(message)
}

console.log(greeting("Mate", "Eloevi"))

console.log()