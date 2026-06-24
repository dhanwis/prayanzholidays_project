// Timer for Bootstrap carousel
document.addEventListener('DOMContentLoaded', function() {
    const carousel = document.querySelector('#mixedSlider');
    if (!carousel) return;

    const progressBar = document.querySelector('#mixedSlider .progress-bar-fill');
    const intervalTime = 5000; // must match data-bs-interval (5 seconds)
    let animationFrame = null;
    let startTime = null;

    function startProgressBar() {
        if (animationFrame) cancelAnimationFrame(animationFrame);
        progressBar.style.width = '0%';
        startTime = performance.now();
        
        function update() {
            const now = performance.now();
            const elapsed = now - startTime;
            let percent = (elapsed / intervalTime) * 100;
            if (percent >= 100) {
                percent = 100;
                progressBar.style.width = '100%';
                cancelAnimationFrame(animationFrame);
                animationFrame = null;
                return;
            }
            progressBar.style.width = percent + '%';
            animationFrame = requestAnimationFrame(update);
        }
        animationFrame = requestAnimationFrame(update);
    }

    function resetProgressBar() {
        if (animationFrame) cancelAnimationFrame(animationFrame);
        progressBar.style.width = '0%';
        startProgressBar();
    }

    startProgressBar();
    carousel.addEventListener('slide.bs.carousel', function () {
        resetProgressBar();
    });
});