const searchHistory = [];

searchHistory.push("google.com", "github.com", "youtube.com");

searchHistory.pop();

searchHistory.push("stackoverflow.com");

console.log(`სიგრძე: ${searchHistory.length}`);
console.log(`ბოლო ელემენტი: ${searchHistory.at(-1)}`);