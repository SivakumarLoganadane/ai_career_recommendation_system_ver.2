function getRecommendation(){

let interest = document.getElementById("interest").value;

let ai = document.getElementById("ai").value;
let business = document.getElementById("business").value;
let design = document.getElementById("design").value;
let math = document.getElementById("math").value;

fetch("/recommend",{

method:"POST",

headers:{
"Content-Type":"application/json"
},

body:JSON.stringify({
interest:interest,
ai:ai,
business:business,
design:design,
math:math
})

})
.then(res=>res.json())
.then(data=>{

let result = "";

let careers = [];
let scores = [];

data.careers.forEach(c=>{
result += c.career + " - " + c.score + "%<br>";

careers.push(c.career);
scores.push(c.score);
})

document.getElementById("result").innerHTML = result;

showChart(careers,scores)

})

}