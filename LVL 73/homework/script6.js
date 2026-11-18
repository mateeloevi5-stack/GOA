const words = ["python", "java", "c", "javascript", "go"];
const filteredWords = words.filter((w) => w.length > 3);
const upperWords = filteredWords.map((w) => w.toUpperCase());
const result = upperWords.reduce((accumulator, current) => accumulator + " " + current);
console.log(result);