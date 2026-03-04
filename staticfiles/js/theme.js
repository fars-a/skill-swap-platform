document.addEventListener('DOMContentLoaded', function () {
    var sidenavs = document.querySelectorAll('.sidenav');
    M.Sidenav.init(sidenavs);

    var selects = document.querySelectorAll('select');
    M.FormSelect.init(selects);

    // Theme toggle logic
    const toggleBtn = document.getElementById('theme-toggle');
    const toggleBtnMobile = document.getElementById('theme-toggle-mobile');

    // Check local storage for theme
    if (localStorage.getItem('theme') === 'dark') {
        document.body.classList.add('dark-mode');
        document.body.classList.remove('light-mode');
    }

    function toggleTheme() {
        if (document.body.classList.contains('light-mode')) {
            document.body.classList.replace('light-mode', 'dark-mode');
            localStorage.setItem('theme', 'dark');
        } else {
            document.body.classList.replace('dark-mode', 'light-mode');
            localStorage.setItem('theme', 'light');
        }
    }

    if (toggleBtn) {
        toggleBtn.addEventListener('click', function (e) {
            e.preventDefault();
            toggleTheme();
        });
    }

    if (toggleBtnMobile) {
        toggleBtnMobile.addEventListener('click', function (e) {
            e.preventDefault();
            toggleTheme();
        });
    }
});
