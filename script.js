// Smooth Scrolling
document.querySelectorAll('a[href^="#"]').forEach(anchor => {
    anchor.addEventListener('click', function (e) {
        e.preventDefault();
        document.querySelector(this.getAttribute('href')).scrollIntoView({
            behavior: 'smooth'
        });
    });
});

// Scroll Reveal Effect
const observerOptions = {
    threshold: 0.1
};

const observer = new IntersectionObserver((entries) => {
    entries.forEach(entry => {
        if (entry.isIntersecting) {
            entry.target.classList.add('visible');
        }
    });
}, observerOptions);

document.querySelectorAll('.feature-card, .steps li, .board-preview').forEach(el => {
    el.style.opacity = "0";
    el.style.transform = "translateY(30px)";
    el.style.transition = "all 0.8s cubic-bezier(0.4, 0, 0.2, 1)";
    observer.observe(el);
});

// Add a custom style for the reveal
document.head.insertAdjacentHTML('beforeend', `
<style>
    .visible {
        opacity: 1 !important;
        transform: translateY(0) !important;
    }
</style>
`);

// Simple Board Animation
const cells = document.querySelectorAll('.cell');
let currentHighlight = 0;

setInterval(() => {
    cells.forEach(c => c.style.background = "#252525");
    const activeCell = cells[Math.floor(Math.random() * cells.length)];
    if (activeCell.innerText === "") {
        activeCell.style.background = "rgba(255, 255, 255, 0.05)";
    } else {
        activeCell.style.background = activeCell.innerText === "X" ? "rgba(66, 165, 245, 0.1)" : "rgba(255, 112, 67, 0.1)";
    }
}, 2000);

// Hero Button Interactivity
document.querySelector('.cta-primary').addEventListener('click', () => {
    alert("Launching the Tic-Tac-Toe interface...");
    // In a real scenario, this would route to the game or start the process
});
