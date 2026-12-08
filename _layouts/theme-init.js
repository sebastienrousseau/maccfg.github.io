/*
 * SPDX-FileCopyrightText: 2026 Sebastien Rousseau
 * SPDX-License-Identifier: Apache-2.0 OR MIT
 */
/*
 * Runs before first paint, so a stored colour choice applies without a
 * flash of the other palette. With no stored choice the attribute stays
 * off and the stylesheet follows prefers-color-scheme.
 */
(function () {
  var root = document.documentElement;
  root.classList.remove('no-js');
  try {
    var saved = localStorage.getItem('theme');
    if (saved === 'dark' || saved === 'light') {
      root.setAttribute('data-theme', saved);
    }
  } catch {
    /* Storage blocked: the OS preference applies. */
  }
})();
