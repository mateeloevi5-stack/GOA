// 2
const book = {
  title: "ვეფხისტყაოსანი",
  author: "შოთა რუსთაველი",
  year: 1189
};
console.log(book.author);

// 3
const book1 = {
  title: "ვეფხისტყაოსანი",
  author: "შოთა რუსთაველი",
  year: 1189
};
book.year = 2024;
console.log(book1);

// 4
const user = {
  name: "ნინო",
  age: 25
};
user.email = "nino@example.com";
console.log(user);

// 5
const calculator = {
  num1: 15,
  num2: 27,
  add() {
    return this.num1 + this.num2;
  }
}
const sum = calculator.add();
console.log(sum);

// 6
const person = {
  firstName: "გიორგი",
  lastName: "ბერიძე",
  sayHello() {
    console.log(`გამარჯობა, მე ვარ ${this.firstName} ${this.lastName}`);
  }
};
person.sayHello();

// 7
const studentProfile = {
  fullName: "მარიამ კვარაცხელია",
  level: "Intermediate",
  skills: ["JavaScript", "HTML", "CSS"],
  introduce() {
    return `გამარჯობა, მე ვარ ${this.fullName}, ჩემი დონეა ${this.level} და ჩემი პირველი უნარია ${this.skills[0]}.`;
  }
};
console.log(studentProfile.introduce());

// 8
const tripPlan = {
  transport: {
    train: {
      departure: "თბილისი",
      arrival: "ბათუმი",
      duration: "5 საათი",
      getRouteInfo() {
        return `მატარებელი: ${this.departure} -> ${this.arrival} (ხანგრძლივობა: ${this.duration})`;
      }
    },
    flight: {
      departure: "თბილისი",
      arrival: "რომი",
      duration: "4 საათი 30 წუთი",
      getRouteInfo() {
        return `ფრენა: ${this.departure} -> ${this.arrival} (ხანგრძლივობა: ${this.duration})`;
      }
    }
  },
  accommodation: {
    city: "რომი",
    nights: 4,
    pricePerNight: 120,
    totalCost() {
      return this.nights * this.pricePerNight;
    }
  }
};

console.log("Train data:", tripPlan.transport.train.departure, tripPlan.transport.train.arrival, tripPlan.transport.train.duration);
console.log("Flight data:", tripPlan.transport.flight.departure, tripPlan.transport.flight.arrival, tripPlan.transport.flight.duration);
console.log("Accommodation data:", tripPlan.accommodation.city, tripPlan.accommodation.nights, tripPlan.accommodation.pricePerNight);

console.log(tripPlan.transport.train.getRouteInfo());
console.log(tripPlan.transport.flight.getRouteInfo());
console.log("საცხოვრებლის ჯამური ღირებულება:", tripPlan.accommodation.totalCost(), "€");

// 9
const TripPlan1 = {
  transport: {
    train: {
      departure: "თბილისი",
      arrival: "ბათუმი",
      duration: "5 საათი",
      getRouteInfo() {
        return `მატარებელი: ${this.departure} -> ${this.arrival} (${this.duration})`;
      }
    },
    flight: {
      departure: "თბილისი",
      arrival: "რომი",
      duration: "4 საათი 30 წუთი",
      getRouteInfo() {
        return `ფრენა: ${this.departure} -> ${this.arrival} (${this.duration})`;
      }
    }
  },
  accommodation: {
    city: "რომი",
    nights: 4,
    pricePerNight: 120,
    totalCost() {
      return this.nights * this.pricePerNight;
    }
  }
};

console.log(TripPlan1.transport.train, TripPlan1.transport.flight, TripPlan1.accommodation);
console.log(TripPlan1.transport.train.getRouteInfo());
console.log(TripPlan1.transport.flight.getRouteInfo());
console.log(TripPlan1.accommodation.totalCost());