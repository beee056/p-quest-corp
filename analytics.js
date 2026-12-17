// 問い合わせにつながるリンクのクリックを Google アナリティクスのイベントとして記録する
(function () {
  function linkType(href) {
    if (href.indexOf('forms.gle') !== -1 || href.indexOf('docs.google.com/forms') !== -1) return 'form';
    if (href.indexOf('lin.ee') !== -1) return 'line';
    if (href.indexOf('mailto:') === 0) return 'email';
    if (href.indexOf('lp.p-quest.com') !== -1) return 'lighthouse_lp';
    return null;
  }
  document.addEventListener('click', function (event) {
    var link = event.target.closest && event.target.closest('a[href]');
    if (!link || typeof window.gtag !== 'function') return;
    var href = link.getAttribute('href') || '';
    var type = linkType(href);
    if (!type) return;
    window.gtag('event', 'contact_click', {
      link_type: type,
      link_text: (link.textContent || '').trim().slice(0, 60),
      page_path: location.pathname
    });
  });
})();
