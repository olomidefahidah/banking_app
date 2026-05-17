// ==================== CLIENT-SIDE FUNCTIONALITY ====================

document.addEventListener('DOMContentLoaded', () => {
    // Add any client-side functionality here
    console.log('VIBE FUNDS loaded successfully');

    // Auto-hide alerts after 5 seconds
    const alerts = document.querySelectorAll('.alert');
    alerts.forEach(alert => {
        setTimeout(() => {
            alert.style.opacity = '0';
            setTimeout(() => {
                alert.style.display = 'none';
            }, 300);
        }, 5000);
    });
});