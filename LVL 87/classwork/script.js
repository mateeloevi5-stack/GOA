// 1) გაქვს ლეპტოპების მასივი, იპოვე ყველაზე ძვირი და გამოიტანე კონსოლში

const laptops = [
    { model: "Dell XPS 13", price: 1800 },
    { model: "MacBook Pro 14", price: 2499 },
    { model: "Lenovo ThinkPad X1", price: 2100 },
    { model: "Asus Zephyrus G14", price: 1999 },
];
let mostExpensiveLaptop = laptops[0]

for(const laptop of laptops) {
    if(laptop.price > mostExpensiveLaptop.price) {
        mostExpensiveLaptop = laptop
    }
}
console.log(mostExpensiveLaptop)


// ========================================================================================
// ========================================================================================


// 2) დაბეჭდე მხოლოდ იმ სტუდენტების სახელები, რომელთაც passed === true.

 const students = [
    { name: "Giorgi", score:     85, passed: true },
    { name: "Nika", score: 50, passed: false },
    { name: "Mariam", score: 92, passed: true },
    { name: "Luka", score: 60, passed: false }
];
for (const student of students) {
    if (student.passed) {
        console.log(student.name)
    }
}



// ========================================================================================
// ========================================================================================



// 3) გაფილტრე ისეთი პროდუქტები, რომლებიც 10$-ზე იაფია და დააბრუნე მხოლოდ მათი სათაურების მასივი.

const products = [
  { title: "Pencil", price: 2 },
  { title: "Notebook", price: 5 },
  { title: "Backpack", price: 35 },
  { title: "Ruler", price: 3 },
  { title: "Calculator", price: 40 }
];

const cheapTitles = []
for (const product of products) {
    if (product.price < 10) {
        cheapTitles.push(product.title)
    }
}

console.log(cheapTitles)



// ========================================================================================
// ========================================================================================



// 4) შექმენით movies მასივი, რომელშიც გაერთიანებული იქნება 5 ობიექტი, 
// თითოეულს უნდა ჰქონდეს title და rating-ი. თქვენი დავალებაა ზრდადობის მიხედვით 
// დაალაგოთ ფილმები მათი რეიტინგების მიხედვით.
const movies = [
    {title: "Green Book", rating: 8.2},
    {title: "The Pursuit Of Happiness", rating: 8.0},
    {title: "City Of God", rating: 8.6},
    {title: "Good Will Haunting", rating: 8.4},
    {title: "The Man Who sleeps", rating: 7.5},
];

movies.sort((a, b) => a.rating - b.rating);
console.log(movies)



// ========================================================================================
// ========================================================================================



// 5) შექმენით phones მასივი, რომელშიც იქნება 4 ობიექტი, თითოეულს უნდა 
// ჰქონდეს model და price. იპოვეთ ყველაზე ძვირი ტელეფონი და გამოიტანეთ მისი price

const phones = [
    {model: "samsung galaxy s24", price: 999},
    {model: "iphone 15 pro", price: 1199},
    {model: "google pixel 8", price: 899},
    {model: "xiaomi 12", price: 599},
];

const mostExpensivePhone = phones.reduce((max, phone) => {
    return phone.price > max ? phone.price : max
}, 0)

console.log(mostExpensivePhone)


// ========================================================================================
// ========================================================================================



// 6) შექმენით books მასივი, რომელშიც 5 ობიექტს ჩასვამთ. მათ ექნებათ author, title, pages და year. 
// • კონსოლში გამოიტანეთ თითოეულის title
// • სიაში შეინახეთ მხოლოდ ისეთი წიგნების სათაურები, რომელთა გვერდების რაოდენობაც 200-ს არ აღემატება
// • დასორტეთ მასივი გამოშვების წლის მიხედვით
// • იპოვეთ წიგნები, რომელთა სახელებიც 'A' ზე იწყება 

const books = [
  { author: "Fredrich Nietzche", title: "Thus Spoke Zarathustra", pages: 400, year: 1880 },
  { author: "George Owell", title: "Animal Farm", pages: 100, year: 1950 },
  { author: "Irvin D. Yalom", title: "When Nietzsche Wept", pages: 300, year: 1990 },
  { author: "Fyodor Dostoevsky", title: "White Nights", pages: 100, year: 1950 },
  { author: "Franz Kafka", title: "The Metamorphosis", pages: 150, year: 1900 }
];

for (const book of books) {
  console.log(book.title);
}

const shortBookTitles = [];
for (const book of books) {
  if (book.pages <= 200) {
    shortBookTitles.push(book.title);
  }
}
console.log("Books with <= 200 pages:", shortBookTitles);

books.sort((a, b) => a.year - b.year);
console.log("Sorted by year:", books);

const booksStartingWithA = [];
for (const book of books) {
  if (book.title.startsWith("A")) {
    booksStartingWithA.push(book);
  }
}
console.log("Books starting with 'A':", booksStartingWithA);