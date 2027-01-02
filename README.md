# Lumivarn : les Échos de l'archipel

Jeu PC original de créatures à collectionner, en 2D vue de dessus : 314 Échos, 9 types, 25 zones avec arène (désert et pyramides, neige, mer), 25 grottes, une histoire à choix, des combats classiques au tour par tour, des villages et des châteaux où l'on entre. Jeu solo, sans compte ni connexion.

## Installer

Télécharge **Lumivarn-Installation.exe** dans la [dernière version](https://github.com/Bramss5994/lumivarn/releases/latest), puis ouvre-le. Le programme n'est pas signé : Windows peut afficher « Windows a protégé votre ordinateur ». Dans ce cas : Informations complémentaires, puis Exécuter quand même.

Les mises à jour arrivent ensuite toutes seules : le jeu les télécharge en arrière-plan et les installe au lancement suivant. Les sauvegardes restent dans `AppData\Local\Lumivarn`.

## Sauvegardes

Le menu de lancement permet de continuer, de charger, de copier, d'effacer, d'exporter ou d'importer une partie. Le fichier exporté (`.lumivarn`) s'importe sur un autre PC. Il servira aussi à continuer sur Android (version en développement).

## Graphismes

Le jeu se joue au clavier, à la souris ou à la manette (PlayStation et Xbox, USB ou Bluetooth).

Quatre réglages : Rapide, Équilibrée, Belle et Ultra. Ultra est prévu pour une carte graphique de 4 Go. L'agrandissement AMD FSR 1 est intégré et marche sur toutes les cartes (voir `LICENCES.md`). Chaque effet se règle aussi un par un dans Options.

## Publier une mise à jour

1. Modifier le jeu (`server.js`, `client/`, `shared/`, `assets/`).
2. `python3 installeur/manifeste.py 1.0.1` (nouveau numéro, plus grand que le précédent).
3. Envoyer sur la branche `main`. Les jeux déjà installés se mettent à jour ; GitHub fabrique et teste aussi le nouvel installateur.

Un changement dans `installeur/` (lanceur, moteur) demande une réinstallation.

## Dossiers

`client/` écran de jeu, `shared/` règles et monde, `server.js` moteur du jeu, `parties.js` sauvegardes, `atelier/` outils qui fabriquent les images, `installeur/` lanceur en C et installateur, `tests/` essais automatiques.
