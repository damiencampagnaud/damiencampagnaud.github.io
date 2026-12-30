/*! © 2026 Damien Campagnaud. Tous droits réservés, hors contenus d'autres auteurs cités dans les crédits.
    Copie, modification ou republication interdites sans son autorisation écrite.
    Original : https://damiencampagnaud.github.io/ */
/* Le moteur du modèle : accueil, questions, fin. Pas besoin d'y toucher pour changer les textes. */
const $ = id => document.getElementById(id);

const magma = n => $("magma").style.setProperty("--niveau", 16 + 84 * n / QUESTIONS.length);

function accueil() {
  magma(0);
  $("texte").innerHTML = `<h1>${TITRE}</h1><p>${INTRO}</p><button class="btn grand" id="go">Commencer</button>`;
  $("go").onclick = () => question(0);
}
function question(n) {
  const Q = QUESTIONS[n];
  $("texte").innerHTML = `<p class="doux">Question ${n + 1} sur ${QUESTIONS.length}</p><h2>${Q.q}</h2>
    <div class="rep">${Q.r.map((r, i) => `<button data-i="${i}">${r}</button>`).join("")}</div><p class="retour" id="ret" role="status"></p><button class="btn" id="suite" hidden>Continuer</button>`;
  const boutons = [...document.querySelectorAll(".rep button")];
  boutons.forEach(b => b.onclick = () => {
    const ok = +b.dataset.i === Q.ok;
    b.className = ok ? "juste" : "essai";
    $("ret").className = "retour" + (ok ? " ok" : ""); $("ret").textContent = ok ? Q.oui : Q.non;
    if (!ok) return;
    boutons.forEach(x => x.disabled = true); magma(n + 1);
    $("suite").hidden = false; $("suite").focus();
    $("suite").onclick = () => n + 1 < QUESTIONS.length ? question(n + 1) : fin();
  });
  boutons[0].focus();
}
function fin() {
  $("texte").innerHTML = `<h1>${TITRE}</h1><p>${FIN}</p><button class="btn grand" id="go">Rejouer</button>`;
  $("go").onclick = accueil; $("go").focus();
}
$("recommencer").onclick = accueil;
accueil();
