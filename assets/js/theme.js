// Light/dark toggle. The page follows the system setting until the visitor
// clicks the button; their choice is remembered in this browser only.
(function () {
  var root = document.documentElement;

  function systemTheme() {
    return window.matchMedia && window.matchMedia("(prefers-color-scheme: dark)").matches ? "dark" : "light";
  }

  function current() {
    return root.dataset.theme || systemTheme();
  }

  document.addEventListener("DOMContentLoaded", function () {
    var btn = document.querySelector(".theme-toggle");
    if (!btn) return;
    btn.addEventListener("click", function () {
      var next = current() === "dark" ? "light" : "dark";
      root.dataset.theme = next;
      try { localStorage.setItem("theme", next); } catch (e) { /* private mode: fine */ }
    });

    var year = document.getElementById("year");
    if (year) year.textContent = new Date().getFullYear();
  });
})();
