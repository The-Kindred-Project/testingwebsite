/* The title bar: draws in to a floating glass bar once the page has moved, shows reading progress along its foot,
   takes the tone of the section under it, and opens as a menu on a narrow screen.
   Adapted from the Clove Robotics masthead. */
(function () {
  document.documentElement.classList.add('js');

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

      // The sections under the bar decide its tone. Three points along it vote.
      var box = bar.getBoundingClientRect();
      var y = box.top + box.height / 2;
      var dark = [0.25, 0.5, 0.75].filter(function (share) {
        var under = document.elementsFromPoint(box.left + box.width * share, y).find(function (node) {
          return !header.contains(node);
        });
        return under && under.closest('[data-theme="dark"]');
      }).length;
      if (dark >= 2) bar.dataset.theme = 'dark';
      else delete bar.dataset.theme;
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
    window.matchMedia('(min-width: 861px)').addEventListener('change', function () {
      setOpen(false);
    });

    update();
    window.addEventListener('scroll', schedule, { passive: true });
    window.addEventListener('resize', schedule);
    window.addEventListener('load', schedule);
  }

  // Sections ease in as they reach the screen.
  var reveals = document.querySelectorAll('.reveal');
  if ('IntersectionObserver' in window) {
    var io = new IntersectionObserver(
      function (entries) {
        entries.forEach(function (entry) {
          if (entry.isIntersecting) {
            entry.target.classList.add('in');
            io.unobserve(entry.target);
          }
        });
      },
      { rootMargin: '0px 0px -8% 0px' }
    );
    reveals.forEach(function (node) {
      io.observe(node);
    });
  } else {
    reveals.forEach(function (node) {
      node.classList.add('in');
    });
  }

  var year = document.querySelector('[data-year]');
  if (year) year.textContent = String(new Date().getFullYear());
})();
