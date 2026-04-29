document.addEventListener('DOMContentLoaded', () => {

    // RSVP Buttons
    const rsvpButtons = document.querySelectorAll('button');

    rsvpButtons.forEach(btn => {
        const text = btn.textContent.toLowerCase();

        if (
            text.includes('rsvp') ||
            text.includes('attend') ||
            text.includes('save')
        ) {
            btn.addEventListener('click', () => {
                alert('You have successfully registered for this event!');
            });
        }
    });

    // Smooth Scroll
    document.querySelectorAll('a[href^="#"]').forEach(link => {
        link.addEventListener('click', function (e) {
            const target = document.querySelector(this.getAttribute('href'));

            if (target) {
                e.preventDefault();
                target.scrollIntoView({
                    behavior: 'smooth'
                });
            }
        });
    });

    // Search Filter
    const search = document.querySelector('input[placeholder*="Search"]');

    if (search) {
        search.addEventListener('keyup', function () {
            const term = this.value.toLowerCase();

            document.querySelectorAll('.card').forEach(card => {
                const visible = card.innerText.toLowerCase().includes(term);
                card.parentElement.style.display = visible ? '' : 'none';
            });
        });
    }

    // Publish Button
    const publishBtn = [...document.querySelectorAll('button')]
        .find(btn => btn.textContent.toLowerCase().includes('publish'));

    if (publishBtn) {
        publishBtn.addEventListener('click', () => {
            alert('Prototype event published successfully!');
        });
    }

    console.log('Campus Event Tracker Loaded');

});