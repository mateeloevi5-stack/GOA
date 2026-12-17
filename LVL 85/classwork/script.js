// 1) შექმენით ობიექტი myInfo. დაამატეთ კუთვნილებები name, age, hobbies (array) და მეთოდი greet, რომელიც გამოიტანს 
// მისალმების მესიჯს. დაბეჭდეთ მეთოდი.|

let myInfo = {
    name: "Mate",
    age: 16,
    hobbies: ["Movies", "Music"],
    Greet() {
        console.log(`Hello My name is ${this.name}`)
    }
}

myInfo.Greet()


// ===================================================================
// ===================================================================


// 2) შექმენით ობიექტი car. შიგნით ჩააშენეთ სამი ობიექტი: Mercedes, BMW, Porsche. 
// თითოეულს უნდა ჰქონდეს color, year, engine კუთვნილებები. Mercedes ობიექტში ჩააშენეთ model 
// ობიექტი და მას გაუწერეთ  color, year, engine კუთვნილებები, ასევე მას დაუმატეთ displayInfo მეთოდი. 
// bmw-ს დაუმატეთ displayHP და porsche-ს checkIssues. car-იდან მისი ყველა ობიექტის ყველა კუთვნილება/მეთოდი დაბეჭდეთ კონსოლში.

let car = {
    Mercedes: {
        color: "Black",
        year: 2020,
        engine: "V8",
        model: {
            color: "White",
            year: 2024,
            engine: "V6",
            displayInfo() {
                console.log(this.color, this.year, this.engine)
            }
        }
    },

    BMW: {
        color: "Blue",
        year: 2020,
        engine: "V8",
        displayHP() {
            console.log("390 HP")
        }
    },
    Porsche: {
        color: "Black",
        year: 2020,
        engine: "V8",
        checkIssues() {
            console.log("No issues found")
        }
    }
}

console.log(car.Mercedes.color)
console.log(car.Mercedes.year)
console.log(car.Mercedes.engine)
console.log(car.Mercedes.model.color)
console.log(car.Mercedes.model.year)
console.log(car.Mercedes.model.engine)
car.Mercedes.model.displayInfo()

console.log(car.BMW.color)
console.log(car.BMW.year)
console.log(car.BMW.engine)
car.BMW.displayHP()

console.log(car.Porsche.color)
console.log(car.Porsche.year)
console.log(car.Porsche.engine)
car.Porsche.checkIssues()

