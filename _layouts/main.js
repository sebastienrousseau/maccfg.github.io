/*
 * SPDX-FileCopyrightText: 2026 Sebastien Rousseau
 * SPDX-License-Identifier: Apache-2.0 OR MIT
 */
/*
 * The footer colour toggle. It flips between light and dark from the
 * palette in use (the stored choice, else the OS preference) and stores
 * the choice. Without JavaScript the button is hidden (see .no-js).
 */
(function () {
  var root = document.documentElement;
  var button = document.getElementById('theme-toggle');
  if (!button) return;
  var media = window.matchMedia('(prefers-color-scheme: dark)');

  function current() {
    var set = root.getAttribute('data-theme');
    if (set === 'dark' || set === 'light') return set;
    return media.matches ? 'dark' : 'light';
  }

  function render() {
    var dark = current() === 'dark';
    button.setAttribute('aria-pressed', dark ? 'true' : 'false');
  }

  button.addEventListener('click', function () {
    var next = current() === 'dark' ? 'light' : 'dark';
    root.setAttribute('data-theme', next);
    try {
      localStorage.setItem('theme', next);
    } catch {
      /* Storage blocked: the choice lasts for this page only. */
    }
    render();
  });
  media.addEventListener('change', render);
  render();
})();
