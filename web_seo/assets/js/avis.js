(function () {
  'use strict';

  const BATCH = 6;
  const avisUrl = '/assets/json/avis.json';
  let allReviews = [];
  let filtered = [];
  let shown = 0;

  const reviewsTrack = document.getElementById('reviews-track');
  const loadMoreButton = document.getElementById('btn-load-more');
  const filters = document.getElementById('filtres');
  const packScoresEl = document.getElementById('pack-scores');
  const scoreGlobalEl = document.getElementById('score-global');
  const totalAvisEl = document.getElementById('total-avis');

  if (!reviewsTrack || !loadMoreButton || !filters || !packScoresEl || !scoreGlobalEl || !totalAvisEl) {
    return;
  }

  const stars = (n) => '★'.repeat(n) + '☆'.repeat(5 - n);

  const fmtDate = (iso) => new Date(iso).toLocaleDateString('fr-FR', {
    day: 'numeric',
    month: 'long',
    year: 'numeric'
  });

  function packLabel(name) {
    if (name.includes('Numérique')) return 'Pack Numérique';
    if (name.includes('Standard')) return 'Pack Standard ANTS';
    if (name.includes('Impression')) return 'Pack Impression & Livraison';
    return name;
  }

  function buildCard(review, packName) {
    const card = document.createElement('article');
    const rating = Number(review.reviewRating.ratingValue);
    // Coloration orange (1) → vert (5) : met en évidence l'abondance d'avis positifs.
    card.className = 'review-card review-card--rating-' + Math.min(5, Math.max(1, Math.round(rating)));
    card.setAttribute('role', 'listitem');

    const authorName = review.author && review.author.name ? review.author.name : 'Client';

    card.innerHTML =
      '<div class="review-card__stars" aria-label="Note ' + rating + ' sur 5">' + stars(rating) + '</div>' +
      '<p class="review-card__title">' + review.name + '</p>' +
      '<p class="review-card__body">' + review.reviewBody + '</p>' +
      '<div class="review-card__meta">' +
        '<span>' + authorName + ' · <time datetime="' + review.datePublished + '">' + fmtDate(review.datePublished) + '</time></span>' +
        '<span class="review-card__pack">' + packName + '</span>' +
      '</div>';

    return card;
  }

  function renderBatch() {
    const slice = filtered.slice(shown, shown + BATCH);
    const fragment = document.createDocumentFragment();

    slice.forEach(function (item, index) {
      const card = buildCard(item.review, item.packName);
      card.classList.add('stagger-' + (index % BATCH));
      fragment.appendChild(card);
    });

    reviewsTrack.appendChild(fragment);
    shown += slice.length;
    loadMoreButton.classList.toggle('u-hidden', shown >= filtered.length);
  }

  function applyFilter(pack) {
    reviewsTrack.classList.add('is-filtering');
    window.setTimeout(function () {
      reviewsTrack.innerHTML = '';
      shown = 0;
      filtered = pack === 'all'
        ? allReviews.slice()
        : allReviews.filter(function (review) {
            return review.packName === pack;
          });
      renderBatch();
      reviewsTrack.classList.remove('is-filtering');
    }, 220);
  }

  function updateScores(graph) {
    let sumRating = 0;
    let sumCount = 0;

    packScoresEl.innerHTML = '';

    graph.forEach(function (product) {
      const ar = product.aggregateRating;
      if (!ar) {
        return;
      }

      const rv = parseFloat(ar.ratingValue);
      const rc = parseInt(ar.reviewCount, 10);
      sumRating += rv * rc;
      sumCount += rc;

      const div = document.createElement('div');
      div.className = 'pack-score';
      div.innerHTML =
        '<div class="pack-score__name">' + packLabel(product.name) + '</div>' +
        '<div class="pack-score__rating">' + rv.toFixed(1) + ' <span class="pack-score__stars">' + stars(Math.round(rv)) + '</span></div>' +
        '<div class="pack-score__count">' + rc + ' avis · ' + product.offers.price + ' €</div>';
      packScoresEl.appendChild(div);
    });

    if (sumCount > 0) {
      scoreGlobalEl.textContent = (sumRating / sumCount).toFixed(1) + ' / 5';
      // Le badge affiche volontairement "Nombreux" plutôt que le chiffre exact
      // (réassurance sans s'engager sur un total précis à afficher/maintenir).
    }
  }

  fetch(avisUrl)
    .then(function (response) {
      if (!response.ok) {
        throw new Error(String(response.status));
      }
      return response.json();
    })
    .then(function (data) {
      const graph = Array.isArray(data['@graph']) ? data['@graph'] : [];
      updateScores(graph);

      graph.forEach(function (product) {
        const packName = packLabel(product.name);
        (product.review || []).forEach(function (review) {
          allReviews.push({ review: review, packName: packName });
        });
      });

      allReviews.sort(function (a, b) {
        return new Date(b.review.datePublished) - new Date(a.review.datePublished);
      });

      filtered = allReviews.slice();
      renderBatch();
    })
    .catch(function () {
      reviewsTrack.innerHTML = '<p class="reviews-empty">Les avis ne sont pas disponibles pour le moment.</p>';
      loadMoreButton.classList.add('u-hidden');
    });

  filters.addEventListener('click', function (event) {
    const button = event.target.closest('.pill-filter');
    if (!button) {
      return;
    }

    document.querySelectorAll('.pill-filter').forEach(function (item) {
      item.classList.remove('pill-filter--active');
    });
    button.classList.add('pill-filter--active');
    applyFilter(button.dataset.pack);
  });

  loadMoreButton.addEventListener('click', renderBatch);

  if ('IntersectionObserver' in window) {
    const observer = new IntersectionObserver(function (entries) {
      if (entries[0].isIntersecting && shown < filtered.length) {
        renderBatch();
      }
    }, { rootMargin: '300px' });

    observer.observe(loadMoreButton);
  } else {
    loadMoreButton.classList.add('u-hidden');
  }
})();
