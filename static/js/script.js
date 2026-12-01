/**
 * Intelligent Product Life-Cycle Analysis and Sustainable Recommendation System
 * Client-Side JavaScript Utilities and Interactive Visualizations
 */

document.addEventListener('DOMContentLoaded', function () {
    // 1. Auto-dismiss Bootstrap Alerts after 5 seconds
    const alerts = document.querySelectorAll('.alert-dismissible');
    alerts.forEach(function (alert) {
        setTimeout(function () {
            const bsAlert = bootstrap.Alert.getOrCreateInstance(alert);
            if (bsAlert) {
                bsAlert.close();
            }
        }, 5000);
    });

    // 2. Live Depreciation Calculator in Product Analysis Form
    const origPriceInput = document.getElementById('original_price');
    const marketValueInput = document.getElementById('market_value');
    const ratioBadge = document.getElementById('depreciation_ratio_badge');

    function updateDepreciationRatio() {
        if (!origPriceInput || !marketValueInput || !ratioBadge) return;
        const orig = parseFloat(origPriceInput.value) || 0;
        const mkt = parseFloat(marketValueInput.value) || 0;

        if (orig > 0) {
            const ratio = ((mkt / orig) * 100).toFixed(1);
            ratioBadge.textContent = `${ratio}% of original`;
            if (ratio >= 60) {
                ratioBadge.className = 'badge bg-success';
            } else if (ratio >= 30) {
                ratioBadge.className = 'badge bg-warning text-dark';
            } else {
                ratioBadge.className = 'badge bg-danger';
            }
        } else {
            ratioBadge.textContent = '0% of original';
            ratioBadge.className = 'badge bg-secondary';
        }
    }

    if (origPriceInput && marketValueInput) {
        origPriceInput.addEventListener('input', updateDepreciationRatio);
        marketValueInput.addEventListener('input', updateDepreciationRatio);
        updateDepreciationRatio();
    }
});

// Quick-fill credentials for demonstrator convenience
function fillDemoCredentials(email, password) {
    const emailField = document.getElementById('login_email');
    const passField = document.getElementById('login_password');
    if (emailField && passField) {
        emailField.value = email;
        passField.value = password;
        emailField.focus();
    }
}
