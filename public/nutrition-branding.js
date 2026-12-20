(() => {
  document.title = "Nutrition AI Assistant";

  const faviconUrl = "/public/favicon.svg?v=green-1";
  const iconLinks = document.querySelectorAll('link[rel~="icon"]');

  iconLinks.forEach((link) => {
    link.rel = "icon";
    link.type = "image/svg+xml";
    link.href = faviconUrl;
  });

  if (!iconLinks.length) {
    const link = document.createElement("link");
    link.rel = "icon";
    link.type = "image/svg+xml";
    link.href = faviconUrl;
    document.head.appendChild(link);
  }
})();
