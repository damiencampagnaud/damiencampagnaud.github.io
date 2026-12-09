/* =====================================================
   Comportements du site (chargé sur toutes les pages)
   ===================================================== */

/* ---------- Dépliage : niveaux, années, cartes ----------
   Délégation d'événements : marche aussi pour les cartes
   clonées dans les résultats de recherche. */
document.addEventListener('click', function (event) {
  const trigger = event.target.closest('[data-toggle]');
  if (!trigger) return;

  switch (trigger.dataset.toggle) {
    case 'niveau':
      trigger.nextElementSibling.classList.toggle('open');
      break;

    case 'year':
      trigger.closest('.year-block').classList.toggle('expanded');
      break;

    case 'card': {
      const publication = trigger.closest('.publication-card');
      if (publication) {
        publication.classList.toggle('collapsed');
        break;
      }
      // Cartes Genially : une seule ouverte à la fois
      const card = trigger.closest('.genially-card');
      document.querySelectorAll('.genially-card.expanded').forEach(function (other) {
        if (other !== card) other.classList.remove('expanded');
      });
      card.classList.toggle('expanded');
      break;
    }
  }
});

/* ---------- Copie des adresses e-mail (page Contact) ---------- */
document.addEventListener('click', function (event) {
  const button = event.target.closest('[data-copy]');
  if (!button) return;

  navigator.clipboard.writeText(button.dataset.copy).then(function () {
    const message = document.querySelector('.copy-message');
    if (!message) return;
    message.classList.add('visible');
    clearTimeout(message.hideTimer);
    message.hideTimer = setTimeout(function () {
      message.classList.remove('visible');
    }, 2000);
  });
});

/* ---------- Recherche (lunr) ----------
   Configurée par les attributs data-search-* de .search-section
   (voir _includes/search.html). */
window.addEventListener('load', function () {
  const section = document.querySelector('.search-section[data-search-index]');
  if (!section || typeof lunr === 'undefined') return;

  const input = section.querySelector('.search-box');
  const results = section.querySelector('.search-results');
  const cardSelector = section.dataset.searchCard;
  const hideOriginals = section.dataset.searchHide === 'true';
  const originals = function () {
    return document.querySelectorAll('.year-content ' + cardSelector + ', .niveau-content ' + cardSelector);
  };

  fetch(section.dataset.searchIndex)
    .then(function (response) { return response.json(); })
    .then(function (documents) {
      const index = lunr(function () {
        this.ref('url');
        this.field('title');
        this.field('content');
        documents.forEach(function (doc) { this.add(doc); }, this);
      });

      input.addEventListener('input', function () {
        const query = input.value.trim();
        results.innerHTML = '';

        if (hideOriginals) {
          originals().forEach(function (card) { card.hidden = query !== ''; });
        }
        if (query === '') return;

        let matches;
        try {
          // chaque mot tel quel (avec racinisation) OU en préfixe ("*"),
          // pour trouver aussi les mots en cours de frappe
          matches = index.search(query.split(/\s+/).map(function (word) {
            return word + ' ' + word + '*';
          }).join(' '));
        } catch (e) {
          // syntaxe lunr invalide (ex. ":" ou "~" tapés) : on ignore
          return;
        }

        matches.forEach(function (match) {
          const original = document.querySelector(cardSelector + '[data-url="' + match.ref + '"]');
          if (!original) return;
          const clone = original.cloneNode(true);
          clone.hidden = false;
          clone.classList.add('expanded', 'search-result');
          clone.classList.remove('collapsed');
          results.appendChild(clone);
        });
      });
    });
});
