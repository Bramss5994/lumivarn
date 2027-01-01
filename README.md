# Lumivarn : les Échos de l'archipel

Jeu PC original de créatures à collectionner, en 2D vue de dessus : 212 Échos, 9 types, 11 arènes, 8 donjons, une histoire à choix, des combats tactiques sur grille, seul ou entre amis.

## Installer

Télécharge **Lumivarn-Installation.exe** dans la [dernière version](https://github.com/Bramss5994/lumivarn/releases/latest), puis ouvre-le. Le programme n'est pas signé : Windows peut afficher « Windows a protégé votre ordinateur ». Dans ce cas : Informations complémentaires, puis Exécuter quand même.

Les mises à jour arrivent ensuite toutes seules : le jeu les télécharge en arrière-plan et les installe au lancement suivant. Les sauvegardes restent dans `AppData\Local\Lumivarn`.

## Jouer entre amis

Dans le jeu : Amis (touche F), puis « Créer un lien d'invitation Internet ». Aucun port à ouvrir. Les amis jouent dans leur navigateur, sans rien installer. Le lien passe par un tunnel gratuit de Cloudflare et s'arrête avec la partie.

## Un monde ouvert jour et nuit

Sur un petit serveur loué (Debian ou Ubuntu, 1 Go de mémoire suffit), en root :

```
curl -fsSL https://raw.githubusercontent.com/Bramss5994/lumivarn/main/serveur/installer.sh | bash
```

La commande affiche le lien permanent à partager. Le monde se met à jour tout seul quand personne ne joue.

## Publier une mise à jour

1. Modifier le jeu (`server.js`, `client/`, `shared/`, `assets/`).
2. `python3 installeur/manifeste.py 1.0.1` (nouveau numéro, plus grand que le précédent).
3. Envoyer sur la branche `main`. Les jeux déjà installés se mettent à jour ; GitHub fabrique et teste aussi le nouvel installateur.

Un changement dans `installeur/` (lanceur, moteur) demande une réinstallation.

## Dossiers

`client/` écran de jeu, `shared/` règles et monde, `server.js` partie hébergée, `atelier/` outils qui fabriquent les images, `installeur/` lanceur en C et installateur, `tests/` essais automatiques.
