// Auto hide alerts
document.querySelectorAll('.alert').forEach(el => {
  setTimeout(() => {
    el.style.transition = 'opacity 0.5s';
    el.style.opacity = '0';
    setTimeout(() => el.remove(), 500);
  }, 3000);
});

// Charts (only on dashboard)
if (typeof expCats !== 'undefined' && expCats.length > 0) {
  // PIE CHART
  const pieCtx = document.getElementById('pieChart');
  if (pieCtx) {
    new Chart(pieCtx, {
      type: 'doughnut',
      data: {
        labels: expCats,
        datasets: [{
          data: expAmts,
          backgroundColor: [
            '#ff6384','#36a2eb','#ffcd56','#4bc0c0',
            '#9966ff','#ff9f40','#38a169','#e53e3e','#667eea'
          ],
          borderWidth: 2,
          borderColor: '#fff'
        }]
      },
      options: {
        responsive: true,
        maintainAspectRatio: false,
        plugins: {
          legend: { position: 'bottom', labels: { font: { size: 11 }, padding: 10 } }
        }
      }
    });
  }

  // BAR CHART
  const barCtx = document.getElementById('barChart');
  if (barCtx && typeof months !== 'undefined' && months.length > 0) {
    const labels = months.map(m => monthNames[m]);
    new Chart(barCtx, {
      type: 'bar',
      data: {
        labels: labels,
        datasets: [
          {
            label: 'Income',
            data: incomes,
            backgroundColor: 'rgba(56,161,105,0.7)',
            borderColor: '#38a169',
            borderWidth: 1,
            borderRadius: 4
          },
          {
            label: 'Expense',
            data: expenses,
            backgroundColor: 'rgba(229,62,62,0.7)',
            borderColor: '#e53e3e',
            borderWidth: 1,
            borderRadius: 4
          }
        ]
      },
      options: {
        responsive: true,
        maintainAspectRatio: false,
        plugins: {
          legend: { position: 'bottom', labels: { font: { size: 11 } } }
        },
        scales: {
          y: {
            beginAtZero: true,
            ticks: { font: { size: 10 }, callback: v => '₹' + v.toLocaleString() }
          },
          x: { ticks: { font: { size: 11 } } }
        }
      }
    });
  }
}
