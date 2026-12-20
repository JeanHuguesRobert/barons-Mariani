// Guide et Collecte interactive 1755 - Zéro rétention de données, côté client pur
document.addEventListener("DOMContentLoaded", () => {
  // 1. Guide Conversationnel Borné
  const guideForm = document.getElementById("guide-form");
  const guideInput = document.getElementById("guide-prompt");
  const guideResponse = document.getElementById("guide-response");

  if (guideForm && guideInput && guideResponse) {
    const knowledgeBase = [
      {
        keywords: ["femme", "femmes", "vote", "suffrage", "veuve"],
        response: "Selon <a href='https://www.researchgate.net/publication/393007743_Les_femmes_corses_et_la_politique'>André Fazi (2025)</a>, une femme pouvait dans certaines circonstances représenter son foyer. La Constitution de 1755 ne précise pas les modalités électorales. Pour établir une pratique locale, il faut identifier l’assemblée, la date et les personnes ayant voté."
      },
      {
        keywords: ["nobles douze", "dodici", "statuts", "1571", "gênes", "génois"],
        response: "**Les Nobles Douze (Nobili Dodici) :** Institués par les Statuts de 1571 pour représenter la Terra di Comune auprès du Gouverneur de Gênes à Bastia, leur évolution et leur rôle lors des événements de 1729 restent à documenter précisément. L'hypothèse d'une capture oligarchique est une interprétation à confronter aux sources, et non un constat directement démontré par cette notice."
      },
      {
        keywords: ["corte", "consulte", "dieta", "diète", "novembre"],
        response: "**La Consulte de Corte (16–18 novembre 1755) :** Assemblée générale réunie à Corte ; son acte constitutionnel affirme la légitimité du peuple corse à se gouverner. L'organisation de la Diète, les modalités de représentation et l'évolution institutionnelle entre 1755 et 1769 doivent être étudiées à partir des textes et de leur application, sans projeter les catégories parlementaires actuelles."
      },
      {
        keywords: ["sindacato", "syndicat", "contrôle", "contre-pouvoir", "abus"],
        response: "**Le Sindacato (Chambre des Syndics) :** Institution de reddition des comptes et de contrôle des responsables publics dans le système paolien, issue de traditions antérieures. Ses compétences, son indépendance et les modalités de saisine varient selon les textes et la pratique ; il serait anachronique de l'assimiler sans réserve à une cour constitutionnelle moderne. Voir l'étude de Pierre-Antoine Tomasi sur LUMI (Université de Corse)."
      },
      {
        keywords: ["boswell", "ecosse", "livre", "1768"],
        response: "**James Boswell :** Écrivain écossais qui visite la Corse en 1765 avec une lettre d'introduction de Rousseau. Son ouvrage *An Account of Corsica* (1768), traduit dans toute l'Europe, fait de Pascal Paoli une figure mythique de la liberté et suscite l'enthousiasme des révolutionnaires américains."
      },
      {
        keywords: ["rousseau", "contrat social", "projet", "lumières"],
        response: "**Jean-Jacques Rousseau :** Écrit en 1762 dans *Du Contrat Social* que la Corse est le seul pays d'Europe capable de législation. Invité par Paoli et Buttafoco en 1764, il rédige son *Projet de constitution pour la Corse* en 1765, consacrant l'île comme laboratoire politique des Lumières."
      },
      {
        keywords: ["amérique", "états-unis", "sons of liberty", "paoli", "pennsylvanie"],
        response: "**L'écho américain :** Paoli jouit d'une notoriété documentée dans les milieux favorables aux libertés atlantiques au XVIIIe siècle. Les hommages et toponymes doivent être vérifiés individuellement ; ils ne démontrent pas à eux seuls une transmission juridique directe. La réception américaine de Paoli est documentée, mais une influence directe de la Constitution de 1755 sur les textes constitutionnels américains n'est pas établie par cette seule réception."
      },
      {
        keywords: ["manuscrit", "archives", "cote", "unesco", "original"],
        response: "Les Archives du Pumonti ont confirmé la cote 1 J 7/1. Le <a href='vues.html'>registre des onze vues</a> distingue lectures partielles et passages à vérifier. Il ne constitue pas une transcription intégrale validée."
      }
    ];

    guideForm.addEventListener("submit", (e) => {
      e.preventDefault();
      const query = guideInput.value.trim().toLowerCase();
      if (!query) return;

      guideResponse.innerHTML = "<p><em>Recherche locale parmi les notices disponibles...</em></p>";

      setTimeout(() => {
        let found = null;
        for (const item of knowledgeBase) {
          if (item.keywords.some((kw) => query.includes(kw))) {
            found = item;
            break;
          }
        }

        if (found) {
          guideResponse.innerHTML = `
            <div class="call">
              <p><strong>Réponse bornée au corpus :</strong></p>
              <p>${found.response}</p>
              <p class="muted" style="margin-top: 0.5rem; font-size: 0.85rem;">Notice préprogrammée. <a href="contribuer.html">Proposer une correction</a>. Vérifier les sources et hypothèses dans les dossiers du projet. La question n'est pas transmise à un serveur.</p>
            </div>
          `;
        } else {
          guideResponse.innerHTML = `
            <div class="warn">
              <p><strong>Hors périmètre ou question non résolue dans le corpus :</strong></p>
              <p>La question posée n'a pas trouvé de correspondance directe dans les dossiers probatoires actuels de 1755. Le Guide public applique le principe d'abstention stricte pour éviter toute hallucination historiographique.</p>
              <p>Vous pouvez consulter les chapitres du <a href="manuscrit.html">Manuscrit</a>, les <a href="annexes.html">Annexes</a> ou proposer un amendement via la page <a href="contribuer.html">Contribuer</a>.</p>
            </div>
          `;
        }
      }, 250);
    });
  }

  // 2. Générateur de Contribution & Objection (Collecte engageante)
  const contribForm = document.getElementById("contrib-form");
  const contribOutput = document.getElementById("contrib-output");

  if (contribForm && contribOutput) {
    const view = new URLSearchParams(window.location.search).get("vue");
    if (/^(000[2-9]|001[056])$/.test(view)) {
      document.getElementById("contrib-type").value = "correction_textuelle";
      document.getElementById("contrib-ref").value = "Archives du Pumonti · 1 J 7/1 · FRAD02A_" + view;
    }
    contribForm.addEventListener("submit", (e) => {
      e.preventDefault();
      const type = document.getElementById("contrib-type").value;
      const ref = document.getElementById("contrib-ref").value.trim();
      const text = document.getElementById("contrib-text").value.trim();
      const author = document.getElementById("contrib-author").value.trim() || "Chercheur / Citoyen anonyme";

      if (!text) return;

      const dateStr = new Date().toISOString().split("T")[0];
      const markdown = `---
type: contribution-1755
categorie: ${type}
reference_cible: "${ref}"
auteur: "${author}"
date: "${dateStr}"
---

### Objet de la contribution
${text}

---
*Généré localement via 1755.acorsica.org — Copiez ce bloc et collez-le dans une issue GitHub ou transmettez-le au comité scientifique.*`;

      contribOutput.value = markdown;
      document.getElementById("contrib-result-box").style.display = "block";
    });
  }
});
