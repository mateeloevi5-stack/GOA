// const words = ["Apple", "Banana", "Peach", "Blueberries", "Water"]
// const lastletters = words.map(word=> {
//     return word.slice(-1);
// })

// console.log(lastletters);






// დაწერეთ filter, რომელიც [1, 3.14, 'javaScript', true, 'Hello World', 82] მასივს გაფილტრავს და ახალ სიაში დატოვებს მხოლოდ სტრინგ მონაცემებს.


// const a = [1, 3.14, 'javaScript', true, 'Hello World', 82]

// const Stringa = a.filter(item =>{
//     return typeof item === "string"
// })
// console.log(Stringa);




// findIndex მეთოდით სიტყვების მასივიდან დააბრუნეთ იმ ელემენტის ინდექსი, რომელიც ასო 'L' ზე იწყება.
// const words = ["Lpple", "Banana", "Leach", "Blueberries", "Water"]

// const index = words.findIndex(word =>{
//     return word[0] === "L"
// })

// console.log(index)





const words = ["Apple", "Banana", "Peach", "Blueberries", "Water"]

const index = words.findIndex(word => {
    return word[0] === "L"
})

console.log(index)
