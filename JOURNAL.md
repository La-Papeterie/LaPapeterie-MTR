# Journal des modifications - LaPapeterie-MTR-main

Entrées les plus récentes en haut. Voir `CLAUDE.md` : lire après chaque pull, compléter après chaque push.

## 22/12/2026 - 1.3.0 : s'asseoir dans les véhicules, packs MTR inclus (Bready, avec Claude)

- Clic droit sur un siège d'un véhicule MTR = assis, Maj = debout. 1009 véhicules couverts (MTR, La Papeterie, France, Renfe). Positions dans `vehicle_seats.json`, généré par `tools/gen_seats.py`.
- Fabric : MTR France, AI Passengers, Map Overlay et Sign Addon embarqués dans le jar (`fabric/packs/`, jars non versionnés). Les retirer de `mods/`. Renfe et Traffic restent à part (licence).
- Testé sur Fabric : serveur dédié avec deux clients, train à l'arrêt et en marche (virages compris), A320, téléphérique, et le pack complet en solo. Pas testé : version Forge en jeu (compilée seulement).
- Attention : sièges trouvés par calcul, quelques-uns peuvent manquer ou être mal placés. Pas de siège dans les bateaux.

## 21/12/2026 - Documentation (Yahiito, avec Claude)

- README : la suite présente La Papeterie - Quality of Life à la place des cinq mods réunis (Multimédia, PersoManager, Économie, Véhicules, Temps). Aucun changement de code.

## Reprise du journal (historique récent tiré de git)

- 15/12/2026 - Yahiito : MTR 1.2.7 : textures 64x64 seulement, les autres définitions passent par les packs La Papeterie
- 15/12/2026 - Yahiito : README : corrige la mention des anciens mods
- 14/12/2026 - Yahiito : README : MinePhone et CinemaTV réunis dans Multimédia and More
- 09/12/2026 - Bready : Version 1.2.6 : textures de blocs dessinées en 512 puis réduites, icônes 128 max, plus de niveau Ultra
- 09/12/2026 - Bready : Version 1.2.5 : texture « connecteur sélectionné » à toutes les qualités
- 09/12/2026 - Bready : Version 1.2.4 : horloge à l'heure du monde, inscriptions au pinceau, sièges, tapis raccordés
- 07/12/2026 - Bready214 : Version Fabric 1.20.1 dans fabric/
- 06/12/2026 - Yahiito : Écrans : corrige le crash « Not filled all elements of the vertex »
- 06/12/2026 - Yahiito : README : fonctionnalités classées par thème, ajout de La Papeterie - Temps
- 06/12/2026 - Yahiito : Écrans d'aéroport, A320 MineAir France, heure juste avec TSO
