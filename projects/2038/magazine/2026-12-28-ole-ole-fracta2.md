---
title: "Olé Olé passe en production sur Fracta2"
author: Jean Hugues Noël Robert, baron Mariani
affiliation: "Institut Mariani / C.O.R.S.I.C.A."
date: "2026-12-28"
last_modified_at: "2026-12-28"
status: published-working-delta
version: "0.1"
document_role: magazine
document_kind: field-report
visibility: public
lifecycle_state: working
language: fr
license: CC BY-SA 4.0
update_policy: UP-DEFAULT-REVIEWED
provenance:
  origin_type: operational-observation
  origin_repository: JeanHuguesRobert/barons-Mariani
  origin_ref: "https://github.com/JeanHuguesRobert/inseme/issues/47"
  origin_date: "2026-12-28"
  derived_from:
    - "https://github.com/JeanHuguesRobert/inseme/issues/47"
    - "https://oleole.acorsica.org/"
review:
  status: unreviewed
  reviewed_by: []
---

# Olé Olé passe en production sur Fracta2

Le 28 décembre 2026, Olé Olé a quitté son hébergement Netlify comme chemin de production pour être servi directement par Fracta2.

Le changement n'est pas seulement une modification d'infrastructure. Il constitue une petite expérience concrète de la méthode de Corsica2038 : partir d'une capacité identifiable, la mettre en service par tranches, mesurer ce qui fonctionne réellement et conserver les preuves.

Le domaine public oleole.acorsica.org passe désormais par un CNAME DNS-only vers fracta.fractavolta.com. Caddy sert le frontend ; Magistral/Fracta porte l'API ; les PresenceClaims sont persistés dans Supabase. L'identité de contribution reste pseudonyme et la carte publique travaille sur des agrégats plutôt que sur des profils individuels.

Le test de production a permis de créer une présence à Corte avec place:corte, de vérifier l'écriture dans Supabase, puis de retrouver cette présence dans l'agrégat public. Le contexte territorial peut également recevoir une observation météorologique en temps réel depuis Open-Meteo.

Cette étape donne à Corsica2038 un premier exemple concret d'une capacité territoriale numérique qui n'est plus seulement décrite : elle est accessible, observable et réutilisable. Le paquet technique de migration est [Inseme #47](https://github.com/JeanHuguesRobert/inseme/issues/47), désormais clôturé.

Netlify n'est pas supprimé de l'écosystème. Il reste disponible comme ressource auxiliaire de compute, de preview et d'expérimentation. La règle retenue est simplement de ne pas confondre un instrument d'exécution avec le chemin de production d'un service.

Voir le chapitre [Les capacités territoriales](../manuscript/03-capacites-territoriales.md) pour l'intégration de cette expérience dans le récit principal du Livre Vivant.
