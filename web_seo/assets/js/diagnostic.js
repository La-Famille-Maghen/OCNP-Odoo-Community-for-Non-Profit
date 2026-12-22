/* Diagnostic des besoins : 100 % local, aucune requête réseau. */
(function () {
  'use strict';
  var form = document.getElementById('diagnostic');
  var bilan = document.getElementById('bilan');
  if (!form || !bilan) return;

  var LABELS = { configure: 'configuré(s) en interne', partiel: 'partiel(s)', etude: "à l'étude" };

  function update() {
    var checked = form.querySelectorAll('input:checked');
    bilan.hidden = checked.length === 0;
    if (!checked.length) return;

    var groups = { configure: [], partiel: [], etude: [] };
    checked.forEach(function (box) { groups[box.dataset.statut].push(box.value); });

    var parts = [];
    var lines = [];
    Object.keys(groups).forEach(function (key) {
      if (!groups[key].length) return;
      parts.push(groups[key].length + ' ' + LABELS[key]);
      lines.push('- ' + LABELS[key] + ' : ' + groups[key].join(', '));
    });
    document.getElementById('bilan-texte').textContent =
      'Sur ' + checked.length + ' besoin(s) coché(s) : ' + parts.join(', ') + '.';
    document.getElementById('bilan-mail').href =
      'mailto:' + bilan.dataset.contact +
      '?subject=' + encodeURIComponent('OCNP : les besoins de notre association') +
      '&body=' + encodeURIComponent('Bonjour,\n\nNos besoins :\n' + lines.join('\n') +
        '\n\nNom de l\'association :\nSouhaitons-nous être pilote ? :\n');
  }

  form.addEventListener('change', update);
  form.addEventListener('submit', function (e) { e.preventDefault(); });
  update();
})();
