// The navbar lets the mouse through so a card under it keeps its hover (2026-12-12), but a click
// on the bar is still the bar's: it doesn't reach what's underneath, and the pointer stays an arrow.
(function () {
  var nav = document.querySelector(".nav");
  if (!nav) return;
  function under(e) {
    if (nav.contains(e.target)) return false;
    // Enter on a button is a click at 0,0, which is the bar's corner: not the mouse, so not the bar's.
    if (e.type === "click" && !e.detail) return false;
    var r = nav.getBoundingClientRect();
    return e.clientY >= r.top && e.clientY < r.bottom && e.clientX >= r.left && e.clientX < r.right;
  }
  ["mousedown", "click", "auxclick", "dblclick"].forEach(function (type) {
    addEventListener(type, function (e) {
      if (under(e)) { e.preventDefault(); e.stopPropagation(); }
    }, true);
  });
  addEventListener("mousemove", function (e) {
    document.documentElement.classList.toggle("nav-over", under(e));
  }, { passive: true });
})();
