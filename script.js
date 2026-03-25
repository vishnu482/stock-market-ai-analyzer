const ctx = document.getElementById('chart');

new Chart(ctx, {
type: 'line',
data: {
labels: ['Mon','Tue','Wed','Thu','Fri','Sat','Sun'],
datasets: [{
label: 'Market Trend',
data: [120,130,125,140,150,145,160],
borderWidth: 2
}]
},
options: {
scales: {
y: {
beginAtZero:false
}
}
}
});