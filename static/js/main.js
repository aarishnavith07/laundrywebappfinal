// Main JS file
console.log('Laundry app loaded');

document.addEventListener('DOMContentLoaded', () => {
    // User Menu Dropdown Logic
    const userMenuBtn = document.getElementById('user-menu-button');
    const userMenuDropdown = document.getElementById('user-menu-dropdown');

    if (userMenuBtn && userMenuDropdown) {
        // Toggle on click
        userMenuBtn.addEventListener('click', (e) => {
            e.stopPropagation(); // Prevent event from bubbling to document
            userMenuDropdown.classList.toggle('hidden');
        });

        // Close when clicking outside
        document.addEventListener('click', (e) => {
            if (!userMenuBtn.contains(e.target) && !userMenuDropdown.contains(e.target)) {
                userMenuDropdown.classList.add('hidden');
            }
        });
    }
});
