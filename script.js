// small helper functions for UI interactions
document.addEventListener("DOMContentLoaded", function() {
  // Example: auto-hide alerts
  const alerts = document.querySelectorAll(".alert");
  alerts.forEach(a => {
    setTimeout(() => {
      try { a.classList.add("fade"); a.style.transition = "opacity 0.6s"; a.style.opacity = 0; } catch(e){}
    }, 4000);
  });
});
