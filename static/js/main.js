// Toast notification
function showToast(message) {
    const toast = document.getElementById('toast');
    if (!toast) return;
    toast.textContent = message;
    toast.classList.add('show');
    setTimeout(() => toast.classList.remove('show'), 3000);
}

// Update cart badge
function updateCartBadge(count) {
    const badge = document.getElementById('cartBadge');
    if (badge) badge.textContent = count;
}

// Add to cart
async function addToCart(productId, qty = 1) {
    try {
        const res = await fetch('/api/cart/add', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ product_id: productId, qty }),
        });
        const data = await res.json();
        if (data.success) {
            updateCartBadge(data.cart_count);
            showToast(data.message);
        } else {
            showToast(data.message || 'Could not add to cart.');
        }
    } catch {
        showToast('Something went wrong. Please try again.');
    }
}

// Update cart quantity
async function updateCart(productId, qty) {
    const res = await fetch('/api/cart/update', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ product_id: productId, qty }),
    });
    return res.json();
}

// Remove from cart
async function removeFromCart(productId) {
    const res = await fetch('/api/cart/remove', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ product_id: productId }),
    });
    return res.json();
}

// Toggle password visibility
function togglePassword(inputId) {
    const input = document.getElementById(inputId);
    const icon = input.parentElement.querySelector('.toggle-password i');
    if (input.type === 'password') {
        input.type = 'text';
        icon.classList.replace('fa-eye', 'fa-eye-slash');
    } else {
        input.type = 'password';
        icon.classList.replace('fa-eye-slash', 'fa-eye');
    }
}

// Auto-dismiss flash messages
document.querySelectorAll('[data-flash]').forEach(flash => {
    setTimeout(() => {
        flash.style.opacity = '0';
        flash.style.transform = 'translateX(100%)';
        flash.style.transition = 'all 0.3s ease';
        setTimeout(() => flash.remove(), 300);
    }, 4000);
});

// Add to cart buttons on product cards
document.addEventListener('DOMContentLoaded', () => {
    document.querySelectorAll('.add-to-cart-btn').forEach(btn => {
        btn.addEventListener('click', (e) => {
            e.preventDefault();
            e.stopPropagation();
            const card = btn.closest('.product-card');
            addToCart(btn.dataset.id, 1);

            // Quick visual feedback
            btn.innerHTML = '<i class="fas fa-check"></i> Added!';
            btn.style.background = 'linear-gradient(to bottom, #55efc4, #00b894)';
            setTimeout(() => {
                btn.innerHTML = '<i class="fas fa-cart-plus"></i> Add to Cart';
                btn.style.background = '';
            }, 1500);
        });
    });

    // Hero slider auto-rotate dots
    const dots = document.querySelectorAll('.hero-dots .dot');
    let currentDot = 0;
    if (dots.length > 1) {
        setInterval(() => {
            dots[currentDot].classList.remove('active');
            currentDot = (currentDot + 1) % dots.length;
            dots[currentDot].classList.add('active');
        }, 5000);
    }
});
