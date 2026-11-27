# Seeing Without Illuminating / Voir sans éclairer

**A Photometric and Operational Approach to Olbers’ Paradox and the Existence of Night**  
**Une approche photométrique et opérationnelle du paradoxe d’Olbers et de l’existence de la nuit**

* **Author / Auteur :** Martin Nguetsop ([ORCID: 0009-0005-1253-3829](https://orcid.org/0009-0005-1253-3829))
* **English Preprint (Zenodo):** [https://doi.org/10.5281/zenodo.24574266](https://doi.org/10.5281/zenodo.24574266)
* **Version française (Zenodo):** [https://doi.org/10.5281/zenodo.24574815](https://doi.org/10.5281/zenodo.24574815)
* **HAL (EN — awaiting moderation):** `hal-05883979v1` ([https://hal.science/hal-05883979](https://hal.science/hal-05883979))
* **HAL (FR — en attente de modération) :** `hal-05883983v1` ([https://hal.science/hal-05883983](https://hal.science/hal-05883983))
* **License:** [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

---

## English Overview

Why is the night sky dark if the Universe contains countless stars? Without challenging standard cosmological mechanisms (finite age of the Universe, finite speed of light, cosmic expansion) or the idealized nature of the bright-sky hypothesis known as “Olbers’ paradox,” this methodological and epistemological note proposes a photometric and operational reformulation centered on the local reception of discrete contributions.

### Key Concepts
1. **Point Visibility vs. Perceptible Illumination:** Operational distinction between the threshold for direct point detection ($\Phi_{\text{vis}}$) and the threshold required to produce perceptible environmental illumination ($\Phi_{\text{ill}}$).
2. **Source-Invariance Principle:** The luminous state of a local point depends solely on the received photon fluxes relative to operational reception thresholds, regardless of the nature or distance of the emitting sources.
3. **Everyday Local Regimes:** Application to Earth’s rotation and to a discrete point source in a courtyard.

### Open Questions
1. Can multiple discrete sources that are individually non-illuminating produce perceptible illumination, and how should their combined effect on a target be modeled?
2. How can the point-visibility threshold ($\Phi_{\text{vis}}$) and perceptible illumination threshold ($\Phi_{\text{ill}}$) be precisely characterized and quantified?

### Citation (APA)
> Nguetsop, M. (2026). *Seeing Without Illuminating: A Photometric and Operational Approach to Olbers' Paradox and the Existence of Night*. Zenodo. [https://doi.org/10.5281/zenodo.24574266](https://doi.org/10.5281/zenodo.24574266)

---

## Présentation en français

Pourquoi la nuit est-elle sombre si l’Univers abrite d’innombrables étoiles ? Sans remettre en cause les arguments cosmologiques classiques (âge fini de l’Univers, vitesse finie de la lumière, expansion cosmique) ni le caractère idéalisé de l’hypothèse d’un ciel nocturne brillant dite « paradoxe d’Olbers », cette note méthodologique et épistémologique propose une reformulation photométrique et opérationnelle centrée sur la réception locale de contributions issues de sources discrètes.

### Concepts clés
1. **Visibilité ponctuelle vs éclairement perceptible :** Distinction opérationnelle entre le seuil de détection ponctuelle directe ($\Phi_{\text{vis}}$) et le seuil requis pour produire un éclairement environnemental perceptible ($\Phi_{\text{écl}}$).
2. **Principe d’invariance par rapport à la source :** L’état lumineux d’un point quelconque est déterminé uniquement par les flux locaux reçus par rapport aux seuils de réception, indépendamment de la source émettrice.
3. **Situations locales :** Illustration par la rotation terrestre et par une source ponctuelle dans une cour.

### Questions ouvertes
1. Plusieurs sources discrètes individuellement non éclairantes peuvent-elles produire un éclairement perceptible, et comment modéliser leur effet conjoint sur une cible ?
2. Comment caractériser et quantifier précisément les seuils $\Phi_{\text{vis}}$ et $\Phi_{\text{écl}}$ ?

---

## Companion Script / Script compagnon

A standalone Python demonstration script (`photometric_regimes_demo.py`) is included to illustrate the operational regimes ($\Phi_{\text{vis}}$ vs. $\Phi_{\text{ill}}$ / $\Phi_{\text{écl}}$), surface reflection estimates, and cumulative discrete-source scenarios using only the Python standard library.

Un script Python autonome (`photometric_regimes_demo.py`) est fourni pour illustrer les régimes opérationnels ($\Phi_{\text{vis}}$ vs $\Phi_{\text{ill}}$ / $\Phi_{\text{écl}}$), l'estimation de la luminance réfléchie et l'effet cumulé de sources discrètes, sans dépendance externe.

### Run / Exécution

```bash
python3 photometric_regimes_demo.py
