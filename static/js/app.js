// Tienda El Rinconcito — comportamiento mínimo de la interfaz
document.addEventListener('DOMContentLoaded', function () {
    // Menú móvil
    var toggle = document.getElementById('menu-toggle');
    var nav = document.getElementById('main-nav');
    if (toggle && nav) {
        toggle.addEventListener('click', function () {
            var open = nav.classList.toggle('open');
            toggle.setAttribute('aria-expanded', open ? 'true' : 'false');
        });
    }

    // Cerrar mensajes
    document.querySelectorAll('.message-close').forEach(function (btn) {
        btn.addEventListener('click', function () {
            btn.closest('.message').remove();
        });
    });

    // Evitar doble envío en formularios (estado de "guardando")
    document.querySelectorAll('form[data-loading]').forEach(function (form) {
        form.addEventListener('submit', function () {
            var b = form.querySelector('button[type="submit"]');
            if (b) { b.disabled = true; b.textContent = 'Guardando…'; }
        });
    });
});
