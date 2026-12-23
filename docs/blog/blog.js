// Same language rules as the homepage: ?lang=, then the saved choice, then the browser.
(function () {
  var root = document.documentElement, q = new URLSearchParams(location.search).get('lang'), saved = null;
  try { saved = localStorage.getItem('cc-lang'); } catch (e) {}
  var ok = function (l) { return l === 'en' || l === 'es'; };
  var lang = ok(q) ? q : ok(saved) ? saved : /^es/i.test(navigator.language || '') ? 'es' : 'en';
  function apply(l) {
    lang = l; root.lang = l;
    document.title = root.getAttribute('data-title-' + l);
    try { localStorage.setItem('cc-lang', l); } catch (e) {}
    document.querySelectorAll('a[data-home]').forEach(function (a) {
      var u = new URL(a.getAttribute('href'), location.href); u.searchParams.set('lang', l); a.href = u.toString();
    });
  }
  apply(lang); // before first paint, so the wrong language never flashes
  document.addEventListener('DOMContentLoaded', function () {
    apply(lang);
    document.getElementById('lang').addEventListener('click', function () { apply(lang === 'es' ? 'en' : 'es'); });
  });
})();
