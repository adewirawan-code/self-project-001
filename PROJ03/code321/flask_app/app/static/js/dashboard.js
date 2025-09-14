// Highlight active menu item
document.addEventListener('DOMContentLoaded', function() {
    function setActiveMenu() {
        const currentPath = window.location.pathname;
        const navLinks = document.querySelectorAll('.menu-parent, .menu-child-link');
        
        // Remove existing active classes
        navLinks.forEach(link => link.classList.remove('active'));
        
        // Find and set active link
        navLinks.forEach(link => {
            const href = link.getAttribute('href');
            if (href && href !== '#' && currentPath === href) {
                link.classList.add('active');
                
                // If this is a child menu, also highlight its parent
                if (link.classList.contains('menu-child-link')) {
                    const parentMenu = link.closest('.menu-item').querySelector('.menu-parent');
                    if (parentMenu) {
                        parentMenu.classList.add('active');
                    }
                }
            }
        });
    }
    
    // Set active menu on page load
    setActiveMenu();
    
    // Update active menu on navigation (if using AJAX or SPA-like behavior)
    window.addEventListener('popstate', setActiveMenu);
});