// theme toggle
const themeToggle = document.getElementById('theme-toggle');
const root = document.documentElement;
const saved = localStorage.getItem('site-theme');
if (saved) {
  document.documentElement.setAttribute('data-theme', saved);
}
if (themeToggle) {
  themeToggle.addEventListener('click', () => {
    const cur = document.documentElement.getAttribute('data-theme');
    const next = cur === 'dark' ? 'light' : 'dark';
    document.documentElement.setAttribute('data-theme', next);
    localStorage.setItem('site-theme', next);
  });
}

// mobile check for UPI link
function isMobile() {
  return /Mobi|Android|iPhone|iPad|iPod|BlackBerry|Opera Mini/i.test(navigator.userAgent);
}

// If desktop, disable upi links (user-friendly fallback)
document.addEventListener('DOMContentLoaded', () => {
  const upiLinks = document.querySelectorAll('a.upi-link');
  if (!isMobile()) {
    upiLinks.forEach(a => {
      const original = a.href;
      a.addEventListener('click', (e) => {
        e.preventDefault();
        // open instructions
        alert('UPI links open best on mobile devices. Please use a UPI-capable mobile app (GPay/PhonePe/Paytm) and scan the QR or use the UPI link from your phone.');
      });
    });
  } else {
    // On mobile, allow normal behaviour
  }
});
