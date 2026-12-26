/* The title bar: full width and clear at the top of the page; once the page moves it draws in to a floating
   frosted bar with reading progress along its foot, and on a narrow screen it opens as a menu.
   Adapted from the Clove Robotics masthead. */
(function () {
  var header = document.querySelector('[data-masthead]');
  var bar = header && header.querySelector('[data-bar]');
  var toggle = header && header.querySelector('[data-menu-toggle]');
  var nav = header && header.querySelector('[data-nav]');

  if (header && bar && toggle && nav) {
    var open = false;
    var frame = 0;

    var update = function () {
      frame = 0;
      var travel = document.documentElement.scrollHeight - window.innerHeight;
      var progress = travel > 0 ? Math.min(1, window.scrollY / travel) : 0;
      bar.style.setProperty('--p', progress.toFixed(4));
      header.classList.toggle('scrolled', window.scrollY > 8);
    };
    var schedule = function () {
      if (!frame) frame = requestAnimationFrame(update);
    };

    var setOpen = function (next) {
      open = next;
      header.classList.toggle('menu-open', open);
      toggle.setAttribute('aria-expanded', String(open));
      toggle.setAttribute('aria-label', open ? 'Close menu' : 'Open menu');
    };

    toggle.addEventListener('click', function () {
      setOpen(!open);
    });
    nav.addEventListener('click', function (event) {
      if (event.target.closest('a')) setOpen(false);
    });
    document.addEventListener('pointerdown', function (event) {
      if (open && !header.contains(event.target)) setOpen(false);
    });
    document.addEventListener('keydown', function (event) {
      if (!open) return;
      if (event.key === 'Escape') {
        setOpen(false);
        toggle.focus();
        return;
      }
      if (event.key !== 'Tab') return;
      // Focus stays within the open menu and its toggle.
      var items = [toggle].concat(Array.prototype.slice.call(nav.querySelectorAll('a')));
      var index = items.indexOf(document.activeElement);
      var next = event.shiftKey ? index - 1 : index + 1;
      if (next < 0 || next >= items.length) {
        event.preventDefault();
        items[next < 0 ? items.length - 1 : 0].focus();
      }
    });
    window.matchMedia('(min-width: 761px)').addEventListener('change', function () {
      setOpen(false);
    });

    update();
    window.addEventListener('scroll', schedule, { passive: true });
    window.addEventListener('resize', schedule);
    window.addEventListener('load', schedule);
  }

  // Home-page sections drift in as they are reached. Without
  // IntersectionObserver, or with reduced motion, they simply show.
  var reveal = document.querySelectorAll('[data-reveal]');
  if (
    reveal.length &&
    'IntersectionObserver' in window &&
    !window.matchMedia('(prefers-reduced-motion: reduce)').matches
  ) {
    document.documentElement.classList.add('reveal-pending');
    var observer = new IntersectionObserver(
      function (entries) {
        entries.forEach(function (entry) {
          if (entry.isIntersecting) {
            entry.target.classList.add('is-visible');
            observer.unobserve(entry.target);
          }
        });
      },
      { threshold: 0.12, rootMargin: '0px 0px -6% 0px' }
    );
    reveal.forEach(function (el) {
      observer.observe(el);
    });
  }

  var year = document.querySelector('[data-year]');
  if (year) year.textContent = String(new Date().getFullYear());
})();
