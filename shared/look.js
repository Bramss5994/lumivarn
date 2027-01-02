// Apparence du joueur : nombre de choix pour chaque réglage, et nettoyage de ce qui arrive d'une sauvegarde.
export const LOOK = { sexe: 2, hair: 12, skin: 6, cloth: 12, style: 4, coif: 8, yeux: 8, regard: 5, tenue: 7, trim: 12, pant: 8, bottes: 6, tete: 7, dos: 4, taille: 3 };
export const propre = l => { const o = { hair: 0, skin: 0, cloth: 0, style: 0 }; l = l && typeof l === 'object' ? l : {}; for (const k in LOOK) if (Number.isInteger(l[k]) && l[k] >= 0 && l[k] < LOOK[k]) o[k] = l[k]; return o; };
