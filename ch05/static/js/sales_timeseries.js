# Minimal placeholder chart script - expects Chart.js loaded as chart.js
const ctx = (typeof document !== 'undefined') ? document.getElementById('salesChart')?.getContext('2d') : null;
if(ctx){
  const labels = ['2025-11-01','2025-11-02','2025-11-03','2025-11-04'];
  const data = [1200000, 800000, 950000, 1100000];
  if(typeof Chart !== 'undefined'){
    new Chart(ctx, {
      type: 'line',
      data: { labels, datasets: [{ label: '일별 매출', data }]},
      options: { responsive: true }
    });
  } else {
    ctx.canvas.parentNode.insertAdjacentHTML('beforeend','<p>Chart.js not loaded in this demo.</p>');
  }
}
