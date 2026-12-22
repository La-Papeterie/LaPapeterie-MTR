<div align="center">

# 🚆 La Papeterie - MTR

**Addon pour Minecraft Transit Railway : rails « tout droit » réglables au Pinceau, rails jusqu’à 1000 km/h, nouveaux styles de voie, rames, blocs de gare et billets payés en euros avec La Papeterie - Économie.**

![Version](https://img.shields.io/badge/version-1.2.3-1F3E8C)
![Minecraft](https://img.shields.io/badge/Minecraft-1.20.1-62B47A)
![Forge](https://img.shields.io/badge/Forge-47.x-E04E14)
![Java](https://img.shields.io/badge/Java-17-007396)
![Langue](https://img.shields.io/badge/langue-fran%C3%A7ais-1F3E8C)
![Économie](https://img.shields.io/badge/La%20Papeterie-%C3%89conomie-1F3E8C)
![MTR](https://img.shields.io/badge/MTR-4.0.5%2B-2E7D32)
![Côté](https://img.shields.io/badge/c%C3%B4t%C3%A9-client%20%2B%20serveur-555555)

</div>

---

## Sommaire

- [Fonctionnalités](#-fonctionnalités)
- [Installation](#-installation)
- [Prise en main](#-prise-en-main)
- [Commandes et configuration](#-commandes-et-configuration)
- [Fonctionnement technique](#-fonctionnement-technique)
- [Compiler depuis les sources](#-compiler-depuis-les-sources)
- [La suite La Papeterie](#-la-suite-la-papeterie)
- [Crédits et licence](#-crédits-et-licence)

## ✨ Fonctionnalités

### 🛤️ Rails et voies

- **Tout droit** : dans le menu du **Pinceau** de MTR (clic sur un rail), un bouton *Tout droit : Oui / Non*. Le rail devient une ligne parfaitement droite entre ses deux nœuds, même avec un décalage qui ne tombe pas sur les 16 directions de MTR (5 blocs pour 1 sur le côté, 3 pour 1…).
- **Raccord automatique** : si un autre rail est collé à un bout, le rail « tout droit » part dans son prolongement puis rejoint la ligne en douceur, sans angle. Le raccord se recalcule tout seul quand on ajoute ou retire un rail voisin.
- **Inclinaison N:1** : dans le même menu, un bouton *Inclinaison* (Libre, Axe, 1:1, 2:1, 3:1, 4:1, 5:1, 6:1, 8:1, 10:1, 12:1, 16:1). Le rail part et arrive exactement dans cette direction ; si ses nœuds sont alignés sur cette pente, il est parfaitement droit. Tout rail (MTR ou La Papeterie) qui rejoint un nœud incliné s’y raccorde exactement dans la même direction. Les trains suivent ce tracé réel (pas la courbe MTR d’origine).
- **Rails rapides** : connecteurs de rail à **350, 400, 500, 600, 800 et 1000 km/h**, en version normale et à sens unique (MTR s’arrête à 300 km/h avec le rail diamant).
- **Styles de voie** (menu *Styles* du Pinceau) : traverses béton, traverses bois, ballast + béton, ballast + bois, tram dans la chaussée, tram engazonné, dalle béton de métro.

### 🚆 Véhicules

- **Rames** : *Métro Papeterie*, *TER Papeterie*, *Intercité Papeterie* (électrique et diesel) et *Tram Papeterie* (livrées originales sur des modèles de MTR), plus la rame à grande vitesse *Grande Vitesse Papeterie* (modèle original, livrées argent/prune et bleu/rose), à choisir dans le dépôt MTR.
- **Avion A320** : l’Airbus A320 de MTR a ses propres sons de réacteur (accélération et décélération), et une livrée **MineAir France** (compagnie inventée), à choisir dans le dépôt MTR.
- **Marcher dans les rames** : s’accroupir (Maj) dans un véhicule MTR ne fait plus descendre ; on peut aussi monter en étant accroupi.
- **S’asseoir** : clic droit sur un siège d’un train, d’un métro, d’un tram, d’un avion ou d’un téléphérique MTR (packs compris) ; s’accroupir (Maj) pour se relever. Un siège = un joueur, et tout le monde te voit assis.

### 🚉 Gares et aéroports

- **Blocs de gare** : quai en béton, bordure de quai (liseré blanc côté voie), bande d’éveil de vigilance, banc, poubelle, composteur, panneau de quai, panneau Sortie, horloge. Le quai en béton, la bordure et la bande d’éveil ouvrent les portes des trains comme les quais MTR.
- **Écrans de gare** : *Écran des départs* (bleu) et *Écran des arrivées* (vert), 3 blocs de large, à l’heure du jeu. Les trains viennent des horaires MTR de la gare : tous les joueurs voient la même chose. Clic droit = écran détaillé.
- **Écrans d’aéroport** : *Écran des vols au départ* et *Écran des vols à l’arrivée* (fond noir : heure, vol, destination, porte, statut Embarquement / Dernier appel / Arrivé) et *Écran de porte d’embarquement* (prochain vol du quai le plus proche en grand, heure de départ et vol suivant). La porte est le quai MTR. Clic droit = écran détaillé.
- **Heure Minecraft** : les écrans donnent l’heure de passage en heure du jeu. La vitesse du jour est mesurée en continu, donc l’heure reste juste avec un mod qui change la durée du jour (Time System Overclock…).
- **Annonces en gare** : le *Détecteur de train* se pose **sous un rail**, comme l’annonceur de MTR. Quand un train passe dessus, l’annonce (jingle + phrase en voix de synthèse) est envoyée à tous les joueurs et sort des *Haut-parleurs de gare* de la gare choisie. Clic droit avec le **Pinceau** MTR : phrase, jingle (Carillon, Ding-dong, Trois tons, Arpège doux ou aucun), gare de diffusion et voix Piper (celles installées pour La Papeterie - ColonyLife : siwis, tom, upmc…), avec un bouton Écouter. Le son est en 3D comme les enceintes de La Papeterie - Multimédia and More : chaque haut-parleur a son volume, son panoramique gauche/droite et son retard selon ta position.

### 💶 Billets

- **Billets en euros** : au distributeur de billets MTR, la recharge du solde se paie avec l’argent de **La Papeterie - Économie** (1 € = 1 de solde) : compte bancaire si tu as ta carte sur toi, sinon espèces. Les émeraudes ne servent plus.

### 🎁 Packs MTR inclus (Fabric)

Le jar Fabric contient déjà ces mods, inchangés : ne plus les mettre à part dans `mods/`.

| Pack | Auteur | Licence |
|---|---|---|
| [MTR France Addon 2.0.1](https://github.com/MTR-France-Team/MTR-France-Addon) | Team MTR-FRA | MIT |
| MTR AI Passengers 0.5.0 | MTRAIPassengers | MIT |
| [MTR Map Overlay 1.6.1](https://github.com/teamCreating/MTR-Map-Overlay) | BenLi06 | MIT |
| [MTR Sign Addon 1.1.4](https://github.com/MarcusIsLion/MTR-Sign-Addon) (sources) | MarcusIsLion | GPL-3.0 |

*MTR Renfe Addon* et *MTR Traffic Addon* restent à installer à part : leur licence interdit de les redistribuer dans un autre mod.

## 📦 Installation

**Fabric** : Fabric Loader, Fabric API, **Minecraft Transit Railway 4.0.5** ou plus récent et [La Papeterie - Quality of Life](https://github.com/La-Papeterie/LaPapeterie-QualityOfLife), qui contient Économie. Mettre `lapapeterie_mtr-fabric-X.Y.Z.jar` dans `mods/` **du serveur et de chaque client**.

**Forge** :

1. Installer **Forge 1.20.1** (47.x), **Minecraft Transit Railway 4.0.5** ou plus récent et **La Papeterie - Économie** 1.3.0 ou plus récent.
2. Mettre `lapapeterie_mtr-X.Y.Z.jar` dans le dossier `mods/` **du serveur et de chaque client** : le tracé des rails est calculé des deux côtés.

## 🎮 Prise en main

**Rendre un rail tout droit**
1. Prendre le **Pinceau** de MTR et cliquer sur un rail.
2. Dans le menu, cliquer sur **Tout droit : Non** → le bouton passe à *Oui* et le rail est redressé.
3. Recliquer pour revenir à la courbe normale de MTR.

**Incliner un rail (8:1, 3:1…)** : Pinceau → clic sur un rail → bouton **Inclinaison** : chaque clic passe au choix suivant et s’applique tout de suite (« Libre » = comportement MTR). Les rails collés à ses nœuds suivent automatiquement.

**Styles de voie** : Pinceau → clic sur un rail → *Styles* : les styles « (La Papeterie) » sont dans la liste.

**Rames** : dans l’écran du dépôt MTR, chercher « Papeterie ».

**Billets** : clic droit sur un distributeur de billets MTR, puis *Ajouter* : le prix s’affiche en euros.

**Écrans et annonces** : poser un écran contre un mur dans une gare MTR ; poser un détecteur sous un rail et des haut-parleurs dans la gare ; régler le détecteur avec le Pinceau MTR (clic droit).
Voix : Piper (voix naturelle) si `.minecraft/lapapeterie_mtr/` ou `.minecraft/colonylife/` contient `piper/piper.exe` et `voices/fr_FR-siwis-medium.onnx`, sinon voix Windows.

**Rails rapides et blocs de gare** : onglet créatif *La Papeterie - MTR*. Les connecteurs s’utilisent comme ceux de MTR (clic sur un nœud puis sur l’autre ; accroupi + clic pour poser et relier un nouveau nœud).

## 💬 Commandes et configuration

Aucune commande ni configuration.

## 🔧 Fonctionnement technique

- Un rail « tout droit » porte le marqueur `lapapeterie_straight` dans sa liste de styles : MTR l’enregistre et le synchronise lui-même.
- Des mixins sur `org.mtr.core.data.Rail` et `RailMath` remplacent son tracé : ligne droite exacte, ou courbe de Bézier tangente au rail voisin quand un rail est collé à un bout (à chaque mise à jour des connexions de MTR, serveur et client).
- Un mixin ajoute le bouton au menu du Pinceau (`RailModifierScreen`).
- Styles de voie et rames : fichier `assets/mtr/mtr_custom_resources.json`, que MTR fusionne avec le sien. Générés par `tools/gen_rails.js`, `tools/gen_vehicles.js <assets/mtr extrait du jar MTR>`, `tools/gen_a320.js <assets/mtr>` puis `tools/gen_resources.js`. Les logos de marques réelles sont effacés des livrées.
- Blocs de gare : `tools/gen_blocks.js` (textures, modèles, blockstates, loot tables).
- Billets : mixins sur `PacketAddBalance` (paiement via `EconomyAPI` / `CashHelper`) et `TicketMachineScreen` (prix en euros).
- Sièges : `vehicle_seats.json`, calculé par `tools/gen_seats.py` à partir de la forme des modèles (à relancer quand un pack de véhicules change). Aucun paquet réseau : MTR transmet déjà la position des passagers, un joueur placé sur un siège est donc assis pour tous.
- Les textures des connecteurs rapides sont celles du connecteur diamant de MTR, recolorées par `tools/gen_textures.js`.

## 🛠️ Compiler depuis les sources

1. Copier `MTR-forge-4.0.5+1.20.1.jar` dans `libs/MTR-forge-4.0.5.jar` (voir `libs/README.md`).
2. Publier La Papeterie - Économie en local : `./gradlew publishToMavenLocal` dans son dépôt.
3. Lancer :

```
./gradlew build
```

Le jar est créé dans `build/libs/`.

## 🧩 La suite La Papeterie

La Papeterie est une suite de mods développée par **Bready**, en collaboration avec **Yahiito**. Les projets restent indépendants : leurs dépendances sont indiquées dans chaque dépôt.

| Mod | Auteur | Description |
|---|---|---|
| [La Papeterie - Quality of Life](https://github.com/La-Papeterie/LaPapeterie-QualityOfLife) | Bready, Yahiito | Un seul mod Fabric pour cinq modules : Multimédia and More (téléphones, ordinateurs, cinéma), PersoManager (personnage et vêtements), Économie (euros et banque), Véhicules (stations-service, radars) et Temps (saisons et météo). |
| [La Papeterie - ArchitectureCraft](https://github.com/La-Papeterie/LaPapeterie-ArchitectureCraft) | Bready | Portage 1.20.1 d'ArchitectureCraft : toits, colonnes, arches, fenêtres, escaliers… |
| [La Papeterie - Casino](https://github.com/La-Papeterie/LaPapeterie-Casino) | Bready | Jetons de casino et caisse de change pour MineVegas Casino. |
| [La Papeterie - ColonyLife](https://github.com/La-Papeterie/LaPapeterie-ColonyLife) | Bready | Citoyens MineColonies vivants : discussions par IA, mémoire, affinité. |
| [La Papeterie - EarthHudFix](https://github.com/Bready214/LaPapeterie-EarthHudFix) | Bready | Masque les lignes de debug d'Earth Platform quand l'écran F3 est fermé. |
| [La Papeterie - Electricity](https://github.com/La-Papeterie/LaPapeterie-Electricity) | Bready | Électricité réaliste : volts, ampères, câbles, générateurs, batteries et machines. |
| [La Papeterie - EssentialsX](https://github.com/La-Papeterie/LaPapeterie-EssentialsX) | Yahiito | Commandes essentielles (téléportation, admin, chat, modération) avec rôles et permissions. |
| [La Papeterie - FlenixRoads](https://github.com/La-Papeterie/LaPapeterie-FlenixRoads) | Bready | Portage 1.20.1 de FlenixRoads : routes à hauteur variable, peintures au sol, trottoirs. |
| [La Papeterie - MalisisDoors](https://github.com/La-Papeterie/LaPapeterie-MalisisDoors) | Bready | Portage 1.20.1 de MalisisDoors : portes animées et coulissantes, rideaux, digicode… |
| [La Papeterie - MTR](https://github.com/La-Papeterie/LaPapeterie-MTR) | Yahiito | Addon Minecraft Transit Railway : rails tout droit et rapides, styles de voie, rames, écrans et annonces de gare. |
| [La Papeterie - NoCraft](https://github.com/La-Papeterie/LaPapeterie-NoCraft) | Yahiito | Désactivation des recettes de craft en jeu, par recette ou par mod. |
| [La Papeterie - Qualité](https://github.com/La-Papeterie/LaPapeterie-Qualite) | Yahiito | Un seul écran pour choisir la qualité des textures de chaque mod, de 16x16 à 512x512. |
| [La Papeterie - WorldGuard](https://github.com/La-Papeterie/LaPapeterie-WorldGuard) | Yahiito | Régions protégées avec flags, membres et règles pour chaque mod installé. |

## 📄 Crédits et licence

- Addon pour [Minecraft Transit Railway](https://github.com/Minecraft-Transit-Railway/Minecraft-Transit-Railway) de Jonathan Ho et ses contributeurs. Mod non affilié à l'équipe MTR. Textures des connecteurs et des rames, et modèles des rames, dérivés de ceux de MTR (licence MIT).
- Développé par **Yahiito** pour la suite La Papeterie. Tous droits réservés.

> **Réaliste** : textures redessinées de zéro en 512 px (formes, matières et relief dessinés), dans `lapapeterie_quality/realistic/`. Les textures d'atlas des modèles OBJ et les photos sont repeintes zone par zone (contours lisses, matières).
