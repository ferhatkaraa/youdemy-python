document.addEventListener('DOMContentLoaded', function () {
  const iframes = document.querySelectorAll('iframe[src*="youtube.com/embed"]');
  iframes.forEach((iframe) => {
    iframe.setAttribute('allow', 'accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share');
  });
});
