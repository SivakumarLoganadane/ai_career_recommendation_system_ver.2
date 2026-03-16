function showChart(careers,scores){

const ctx = document.getElementById("careerChart");

new Chart(ctx,{

type:'bar',

data:{
labels:careers,
datasets:[{

label:'Career Match %',
data:scores

}]

}

})

}