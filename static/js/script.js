/**
 * Expense Tracker JavaScript
 * Handles UI interactions, flash alerts auto-dismiss, delete confirmations, and Chart.js visualization.
 */

document.addEventListener('DOMContentLoaded', () => {
  // 1. Auto dismiss flash alert messages after 4 seconds
  const alerts = document.querySelectorAll('.alert');
  if (alerts.length > 0) {
    setTimeout(() => {
      alerts.forEach(alert => {
        alert.style.opacity = '0';
        alert.style.transition = 'opacity 0.5s ease';
        setTimeout(() => alert.remove(), 500);
      });
    }, 4000);
  }

  // 2. Set current date default for expense date inputs if empty
  const dateInput = document.querySelector('input[type="date"]');
  if (dateInput && !dateInput.value) {
    const today = new Date().toISOString().split('T')[0];
    dateInput.value = today;
  }
});

/**
 * Confirm before deleting an expense item
 * @param {Event} event 
 * @param {string} description 
 */
function confirmDelete(event, description) {
  const confirmed = confirm(`Are you sure you want to delete "${description}"?`);
  if (!confirmed) {
    event.preventDefault();
    return false;
  }
  return true;
}

/**
 * Renders the Category Breakdown Chart using Chart.js if present
 * @param {Array<string>} labels 
 * @param {Array<number>} values 
 */
function renderCategoryChart(labels, values) {
  const ctx = document.getElementById('categoryChart');
  if (!ctx) return;

  if (typeof Chart === 'undefined') {
    ctx.parentNode.innerHTML = '<p class="text-center text-muted p-4">Chart library could not be loaded offline. Data is fully visible in table view above.</p>';
    return;
  }

  const backgroundColors = [
    '#4f46e5', // Food / Indigo
    '#0ea5e9', // Travel / Sky
    '#10b981', // Education / Emerald
    '#ec4899', // Shopping / Pink
    '#f59e0b', // Bills / Amber
    '#8b5cf6', // Entertainment / Purple
    '#ef4444', // Health / Red
    '#64748b'  // Other / Slate
  ];

  new Chart(ctx, {
    type: 'doughnut',
    data: {
      labels: labels,
      datasets: [{
        label: 'Total Spent (₹)',
        data: values,
        backgroundColor: backgroundColors.slice(0, labels.length),
        borderWidth: 2,
        borderColor: '#ffffff'
      }]
    },
    options: {
      responsive: true,
      maintainAspectRatio: false,
      plugins: {
        legend: {
          position: 'bottom',
          labels: {
            font: {
              family: "'Inter', sans-serif",
              size: 12
            },
            padding: 16
          }
        },
        tooltip: {
          callbacks: {
            label: function(context) {
              const value = context.parsed || 0;
              return ` ${context.label}: ₹${value.toLocaleString('en-IN', { minimumFractionDigits: 2 })}`;
            }
          }
        }
      },
      cutout: '65%'
    }
  });
}
