// Lumivarn - données du jeu (univers original)
import { FAM3, SUD, GROTTES, SIDE3, livraison } from './suite.js';
export const ELEMENTS = [
  { name: 'Feu', color: '#ff6b35' }, { name: 'Eau', color: '#3aa0ff' }, { name: 'Herbe', color: '#54c04a' }, { name: 'Électrique', color: '#ffcf2e' }, { name: 'Terre', color: '#c08a55' },
  { name: 'Ombre', color: '#a274e0' }, { name: 'Glace', color: '#86e2f4' }, { name: 'Astral', color: '#ff93d2' }, { name: 'Robotique', color: '#a9b9cc' },
];
// Chaque type domine ceux de sa liste (dégâts x1,5) et leur résiste (x0,67).
export const STRONG = [[2, 6, 8], [0, 4], [1, 4], [1, 8], [0, 3], [7, 3], [2, 5], [5, 0], [6, 7]];
export function effectiveness(atk, defs) { let m = 1; for (const d of defs) { if (STRONG[atk].includes(d)) m *= 1.5; else if (STRONG[d].includes(atk)) m *= 0.67; } return m; }
export const weakOf = e => STRONG.flatMap((l, i) => l.includes(e) ? [i] : []);

const S = {};
const add = (id, name, elem, o) => { S[id] = { id, name, elem, cost: 3, min: 1, max: 1, pow: 0, aoe: 0, cd: 0, side: 'enemy', st: 'charge', ...o }; };
add('heurt', 'Heurt', -1, { pow: 52 });
const KIT = [
  ['Escarbille', 'Poing de braise', 'Pluie de cendres', 'Brasier royal', 'Marque ardente', { t: 'burn', v: 10, n: 3 }, 'Cœur de volcan', 'orb slash rain beam smoke nova'],
  ['Jet salé', 'Lame de fond', 'Ressac', 'Grande marée', 'Eau claire', { t: 'heal', v: 34 }, 'Colère des abysses', 'orb slash wave wave heal vortex'],
  ['Épine filante', 'Fouet de ronce', 'Jardin sauvage', 'Colère des racines', 'Entrave de lierre', { t: 'mp', v: -2, n: 2 }, 'Éveil de la forêt', 'orb slash vines vines vines nova'],
  ['Étincelle', 'Choc direct', 'Arc brisé', "Colonne d'orage", 'Surtension', { t: 'atk', v: 30, n: 3 }, 'Ciel déchiré', 'bolt charge bolt beam buff bolt'],
  ['Éclat de pierre', 'Masse de granit', 'Éboulis', 'Chute du mont', 'Peau de roche', { t: 'def', v: 40, n: 3 }, 'Fin de montagne', 'orb quake rain quake buff quake'],
  ['Souffle gris', 'Griffe voilée', 'Nappe trouble', 'Nuit sans fond', 'Vertige', { t: 'ap', v: -2, n: 1 }, 'Dernière veille', 'smoke slash smoke vortex vortex nova'],
  ['Aiguille froide', 'Croc gelé', 'Bourrasque', 'Hiver soudain', 'Sol gelé', { t: 'mp', v: -2, n: 2 }, 'Âge de glace', 'orb slash rain crystals crystals crystals'],
  ["Rai d'étoile", 'Poussée lunaire', 'Poussière céleste', 'Chute de comète', 'Lueur douce', { t: 'heal', v: 34 }, 'Nuit des mille étoiles', 'beam charge stars rain heal stars'],
  ['Boulon perdu', 'Piston', 'Tempête de rouages', 'Rayon chirurgical', 'Protocole bouclier', { t: 'def', v: 45, n: 3 }, 'Surcharge finale', 'gears charge gears beam buff nova'],
];
KIT.forEach((k, e) => {
  const st = k[7].split(' '), fx = k[5], ally = ['heal', 'atk', 'def'].includes(fx.t);
  add(`a${e}`, k[0], e, { min: 1, max: 5, pow: 42, st: st[0] }); add(`b${e}`, k[1], e, { cost: 4, pow: 80, st: st[1] });
  add(`c${e}`, k[2], e, { cost: 4, min: 2, max: 5, pow: 46, aoe: 1, cd: 2, st: st[2] }); add(`d${e}`, k[3], e, { cost: 5, min: 1, max: 4, pow: 100, cd: 3, st: st[3] });
  add(`e${e}`, k[4], e, { cost: 3, min: ally ? 0 : 1, max: 4, pow: ally ? 0 : 20, cd: 2, side: ally ? 'ally' : 'enemy', fx, st: st[4] }); add(`u${e}`, k[6], e, { cost: 6, min: 1, max: 5, pow: 118, aoe: 1, cd: 5, st: st[5], big: 1 });
});
// Techniques apprises plus tard : vive (niv. 5), tenace (28), lourde (50), de zone (75), interdite (110), ultime (150)
const KIT2 = [
  ['Étincelle vive', 'Morsure de braise', 'Poing du volcan', 'Mer de lave', 'Cœur du soleil', 'Dernier jour du feu', { t: 'burn', v: 1 }, 'orb slash charge wave nova nova'],
  ['Jet salé', 'Étreinte glauque', 'Marteau des marées', 'Mousson', 'Œil de la fosse', 'Le grand Déluge', { t: 'mp', v: -2, n: 2 }, 'orb vortex charge rain vortex wave'],
  ['Feuille filante', 'Sève collante', 'Tronc bélier', 'Forêt en marche', 'Racine-monde', 'Printemps absolu', { t: 'mp', v: -2, n: 2 }, 'slash vines charge vines vines nova'],
  ['Pichenette statique', 'Poil hérissé', 'Foudre-marteau', 'Orage en cage', 'Ligne à haute tension', 'Colère du ciel', { t: 'ap', v: -2, n: 1 }, 'bolt smoke charge rain beam bolt'],
  ['Jet de gravier', 'Sable aveuglant', 'Coup de bélier', 'Avalanche', 'Faille ouverte', 'Naissance d\'une montagne', { t: 'ap', v: -2, n: 1 }, 'orb smoke charge quake quake quake'],
  ['Ombre rapide', 'Murmure noir', 'Faux du soir', 'Nuée de corbeaux', 'Éclipse privée', 'Le monde sans lampe', { t: 'ap', v: -2, n: 1 }, 'slash smoke slash rain vortex vortex'],
  ['Flocon tranchant', 'Haleine bleue', 'Masse de glacier', 'Blizzard blanc', 'Zéro parfait', 'Hiver éternel', { t: 'mp', v: -2, n: 2 }, 'slash smoke charge rain crystals crystals'],
  ['Clin d\'étoile', 'Berceuse lunaire', 'Poing de comète', 'Pluie de Perséides', 'Trou de serrure du ciel', 'Première lumière', { t: 'ap', v: -2, n: 1 }, 'beam bell charge stars vortex nova'],
  ['Vis express', 'Court-circuit', 'Presse hydraulique', 'Essaim de drones', 'Canon de siège', 'Protocole fin du monde', { t: 'ap', v: -2, n: 1 }, 'gears bolt charge gears beam nova'] ];
KIT2.forEach((k, e) => { const st = k[7].split(' '); [['f', 50, 3, 0], ['g', 64, 4, 0], ['h', 92, 5, 0], ['i', 88, 5, 1], ['j', 128, 6, 0], ['k', 145, 6, 1]].forEach(([q, pow, cost, aoe], n) => add(`${q}${e}`, k[n], e, { cost, pow, aoe, min: 1, max: 5, cd: n > 2 ? 4 : 1, st: st[n], ...(q === 'g' ? { fx: k[6] } : {}), ...(n > 3 ? { big: 1 } : {}) })); });
export const SKILLS = S;

// nom x3, silhouette, types, tendance (pv, atk, def, vit), technique signature, style d'animation
const FAM = [
  ['Broussin Broussard Broussaroc', 'quad', [2], [105, 50, 54, 46], "Charge du sous-bois", 'charge'],
  ['Pollinet Pollivole Pollitempête', 'bug', [2, 3], [84, 54, 44, 64], "Pollen étourdissant", 'smoke'],
  ['Chapeline Chapelore Chapelombre', 'quad', [2, 5], [110, 48, 52, 38], "Sommeil des spores", 'smoke'],
  ['Ramurin Ramurelle Ramurroi', 'stag', [2], [98, 55, 50, 55], "Branche-mère", 'vines'],
  ['Lianou Lianeska Lianaconde', 'serp', [2, 1], [96, 54, 46, 52], "Étreinte de liane", 'vines'],
  ['Tisonnet Tisondre Tisonarque', 'quad', [0], [92, 58, 44, 60], "Griffes de tison", 'slash'],
  ['Ambrelle Ambrevol Ambregarde', 'bird', [0], [84, 58, 42, 68], "Pluie d'ambre", 'rain'],
  ['Scoriot Scorifer Scoriarche', 'golem', [0, 4], [112, 52, 58, 32], "Éruption paresseuse", 'quake'],
  ['Lampyr Lampyron Lampyrax', 'bug', [0, 7], [82, 60, 42, 62], "Ballet de lucioles", 'stars'],
  ['Fumerin Fumerolle Fumancien', 'wisp', [0, 5], [80, 62, 42, 62], "Encens du soir", 'smoke'],
  ['Clapotin Clapotis Clapoural', 'fish', [1], [98, 54, 48, 54], "Cap sur la houle", 'wave'],
  ['Nacrette Nacrelune Nacrépée', 'shell', [1, 7], [108, 46, 62, 34], "Torsade de nacre", 'beam'],
  ['Ondulin Ondulune Ondulame', 'jelly', [1], [96, 56, 46, 50], "Valse des rubans", 'wave'],
  ['Pincelot Pincevague Pincemarée', 'crab', [1, 4], [102, 56, 56, 38], "Rayon du phare", 'beam'],
  ['Anguillou Anguillard Anguillune', 'serp', [1, 3], [90, 58, 44, 62], "Décharge lunaire", 'bolt'],
  ['Résonin Résonaute Résonorage', 'quad', [3], [88, 58, 44, 68], "Note tonnante", 'bell'],
  ['Crépitou Crépitaile Crépitonnerre', 'bird', [3], [82, 60, 42, 70], "Plongeon survolté", 'charge'],
  ['Bobinou Bobinion Bobinarc', 'bug', [8, 3], [92, 54, 54, 50], "Bobine en boucle", 'bolt'],
  ['Filamou Filamède Filaméduse', 'jelly', [3, 1], [90, 60, 44, 54], "Filament blanc", 'beam'],
  ['Galetin Galetor Galetitan', 'golem', [4], [118, 52, 60, 28], "Chute du cairn", 'quake'],
  ['Cuirassou Cuirassel Cuirassaut', 'shell', [4], [112, 50, 64, 30], "Roulé de tuiles", 'charge'],
  ['Gravillon Gravicorne Gravimont', 'stag', [4, 2], [106, 54, 56, 42], "Corne des cimes", 'charge'],
  ['Crabouille Crabastion Crabastille', 'crab', [4, 0], [106, 56, 58, 34], "Herse de braise", 'slash'],
  ['Voilin Voilombre Voilespectre', 'wisp', [5], [82, 62, 42, 62], "Linceul tiède", 'vortex'],
  ['Moisillon Moisombre Moisissaure', 'shroom', [5, 2], [108, 52, 50, 36], "Compost vorace", 'vines'],
  ['Corvelin Corvebrume Corvenuit', 'bird', [5], [84, 60, 42, 68], "Bec de nuit", 'slash'],
  ['Brumelet Brumelame Brumelarge', 'fish', [5, 1], [94, 56, 46, 56], "Leurre de brume", 'vortex'],
  ['Givrelin Givrelou Givreloup', 'quad', [6], [92, 58, 46, 62], "Hurlement boréal", 'wave'],
  ['Congelet Congelor Congélithe', 'golem', [6, 4], [114, 52, 60, 30], "Trompe de givre", 'crystals'],
  ['Frisquet Frisquaile Frisquaigle', 'bird', [6], [84, 58, 44, 68], "Plume de neige", 'rain'],
  ['Stalacte Stalacerf Stalacroi', 'stag', [6], [98, 56, 50, 54], "Bois de cristal", 'crystals'],
  ['Lunelot Lunelueur Lunéclat', 'wisp', [7], [84, 62, 44, 58], "Croissant rêveur", 'stars'],
  ['Cométin Cométaure Cométoile', 'stag', [7, 0], [90, 60, 44, 64], "Traîne d'étoiles", 'charge'],
  ['Astrelle Astrélytre Astréclipse', 'bug', [7, 5], [84, 60, 44, 62], "Éclipse totale", 'nova'],
  ['Orbille Orbiline Orbital', 'jelly', [7], [98, 56, 48, 46], "Gravité douce", 'vortex'],
  ['Satellou Satellor Satellarque', 'shell', [7, 4], [110, 50, 62, 32], "Pluie de lunes", 'rain'],
  ['Fournelet Fournécaille Fournarque', 'golem', [8, 0], [94, 60, 50, 54], "Fourneau ouvert", 'beam'],
  ['Salinou Salinaile Salinarque', 'drake', [1], [98, 57, 52, 50], "Sel ancien", 'crystals'],
  ['Mousselin Moussécaille Moussarque', 'quad', [2, 4], [104, 54, 56, 44], "Fougère géante", 'vines'],
  ['Antennin Antennole Antennorage', 'quad', [3], [88, 60, 46, 64], "Parabole d'orage", 'bolt'],
  ['Ombrelin Ombrelame Ombrarque', 'bird', [8, 5], [90, 62, 46, 58], "Averse d'acier", 'rain'],
  ['Grésillon Grésécaille Grésarque', 'drake', [6, 1], [96, 57, 54, 50], "Masse de grêle", 'quake'],
  ['Stellin Stellécaille Stellarque', 'quad', [7, 3], [92, 62, 48, 58], "Ligne d'étoiles", 'stars'],
  ['Pétalin Pétalou Pétalune', 'quad', [2, 7], [100, 54, 50, 46], "Semis de lune", 'stars'],
  ['Pavotin Pavotou Pavotardent', 'quad', [0, 2], [92, 60, 44, 52], "Jupon de flammes", 'nova'],
  ['Liserelle Liserine Liserétoile', 'bird', [7], [94, 58, 48, 52], "Trompette d'aube", 'bell'],
  ['Belladou Belladine Belladonuit', 'bug', [5, 2], [94, 58, 46, 52], "Baie noire", 'smoke'],
  ['Edelin Edelou Edelgivre', 'quad', [6, 2], [102, 52, 54, 42], "Toison de gel", 'crystals'],
  ['Nymphin Nymphelle Nymphéale', 'shell', [1, 2], [104, 52, 52, 44], "Perche du passeur", 'wave'],
  ['Tourbelin Tourbelle Tourbéclair', 'shell', [8, 2], [90, 58, 46, 58], "Toupie solaire", 'gears'],
  ['Tokelin Tokémi Tokémaître', 'golem', [4, 5], [116, 50, 62, 28], "Triple grondement", 'bell'],
  ['Masquin Masquelin Masquenuit', 'quad', [5], [102, 56, 54, 40], "Jeu de masques", 'vortex'],
  ['Bûchelin Bûchemin Bûchamane', 'golem', [2, 5], [114, 52, 56, 32], "Coup de souche", 'quake'],
  ['Pilonin Pilonard Pilonnerre', 'stag', [8, 3], [104, 56, 56, 38], "Haute tension", 'bolt'],
  ['Fétichon Fétichaud Fétichardent', 'quad', [0], [104, 58, 52, 38], "Danse du brasero", 'nova'],
  ['Glaçonnet Glaçotem Glaçolosse', 'golem', [6], [114, 52, 60, 28], "Poings de banquise", 'crystals'],
  ['Oraclin Oraclet Oraculaire', 'bird', [8, 7], [98, 60, 52, 42], "Minuit pile", 'gears'],
  ['Raiette Raievague Raiabysse', 'ray', [1, 5], [98, 56, 48, 56], "Voile des abysses", 'vortex'],
  ['Planelin Planéclair Planorage', 'bird', [8, 3], [88, 60, 44, 66], "Hélice éclair", 'gears'],
  ['Mantelin Mantélune Mantétoile', 'fish', [7, 1], [94, 60, 46, 58], "Cape filante", 'stars'],
  ['Voguelin Voguombre Voguenuit', 'fish', [5, 7], [90, 60, 44, 60], "Abordage fantôme", 'wave'],
  ['Glissin Glissegel Glissebanquise', 'fish', [6, 1], [96, 55, 50, 56], "Lames de patin", 'slash'],
  ['Ardoisin Ardoisaile Ardoisiège', 'bird', [4], [104, 54, 56, 44], "Vol feuilleté", 'slash'],
  ['Flottison Flottibraise Flottifournaise', 'jelly', [0, 3], [88, 61, 44, 62], "Montée en flammes", 'nova'],
];
const ANCIENTS = [
  ['Sylvémone', 'stag', [2, 7], "L'arbre du premier jour", 'vines'], ['Mirevoile', 'wisp', [5, 2], 'Mille voiles', 'vortex'], ['Abyssalor', 'fish', [1, 5], 'Cathédrale engloutie', 'wave'], ['Kérauné', 'bird', [3, 0], "Serres de l'orage", 'bolt'],
  ['Monolithar', 'golem', [4, 8], 'Heure du colosse', 'gears'], ['Nocteflore', 'bug', [5, 2], 'Jardin de minuit', 'slash'], ['Pyrarkhan', 'quad', [0, 4], 'Crinière solaire', 'nova'], ['Azurédène', 'serp', [2, 1], 'Cascade du ciel', 'wave'],
  ['Hivernyx', 'quad', [6, 5], 'Aurore muette', 'stars'], ['Glaciarque', 'shell', [6, 4], 'Cité de gel', 'crystals'], ['Tempestral', 'serp', [3, 5], 'Œil du typhon', 'vortex'], ['Aurorion', 'stag', [7, 6], 'Premier matin', 'beam'],
  ['Ferraillon', 'quad', [8, 0], 'Express de minuit', 'charge'], ['Ronçaleine', 'quad', [2, 5], 'Trois couronnes', 'vines'], ['Gyrofane', 'fish', [8, 1], 'Cap plein ciel', 'rain'], ['Miroitaure', 'golem', [7, 4], 'Sept ans de reflets', 'crystals'],
  ['Gobesable', 'serp', [4, 7], 'Dernier grain', 'quake'], ['Lunécorce', 'stag', [7, 2], 'Racines de lune', 'stars'], ['Carillonne', 'jelly', [1, 7], 'Grand orgue', 'bell'], ['Éclipson', 'bug', [5, 8], 'Lance du zénith', 'beam'],
];
export const RARITY = [
  { name: 'Commune', color: '#b9c0c9', w: 10, k: 1, lamp: 1 }, { name: 'Peu commune', color: '#6fd08c', w: 5, k: 1.03, lamp: .85 }, { name: 'Rare', color: '#62b4ff', w: 2, k: 1.07, lamp: .65 },
  { name: 'Épique', color: '#c78bff', w: .7, k: 1.12, lamp: .45 }, { name: 'Légendaire', color: '#ffc83d', w: 0, k: 1, lamp: 1 }, { name: 'Unique', color: '#ff7a7a', w: 0, k: 1, lamp: 1 },
];
const EPIC = new Set([27, 33, 36, 40, 42, 59, 74, 76]), RARE = new Set([65, 67, 70, 73, 75, 8, 11, 14, 18, 22, 32, 34, 37, 39, 41, 45, 47, 51, 56, 57, 60]);
const rarityOf = f => EPIC.has(f) ? 3 : RARE.has(f) ? 2 : f % 3 === 1 ? 1 : 0;
// Techniques signature : huit façons de jouer, réparties entre les familles
const ARCH = [{ cost: 4, max: 1, pow: 88 }, { cost: 4, max: 6, pow: 62 }, { cost: 4, min: 2, max: 5, pow: 54, aoe: 1, cd: 2 }, { cost: 3, max: 3, pow: 40, fx: { t: 'burn', v: 9, n: 3 }, cd: 2 }, { cost: 4, max: 4, pow: 50, fx: { t: 'mp', v: -2, n: 2 }, cd: 2 }, { cost: 5, max: 3, pow: 96, cd: 2 }, { cost: 4, max: 4, pow: 48, fx: { t: 'ap', v: -2, n: 1 }, cd: 3 }, { cost: 5, max: 4, pow: 66, aoe: 1, cd: 3 }];
const MELEE = new Set(['charge', 'slash']);
export const SPECIES = [];
const FAM2 = [
  ['Infusin Infusard Infusopotame', 'quad', [1, 0], [116, 50, 58, 34], "Eau qui chante", 'wave'],
  ['Foliette Folianthe Foliarchive', 'bug', [7, 5], [84, 62, 42, 64], "Page arrachée", 'slash'],
  ['Cactinet Cactusson Cactempereur', 'quad', [2, 4], [104, 54, 60, 38], "Mille aiguilles", 'rain'],
  ['Corallin Corallune Corallarque', 'fish', [1, 7], [96, 58, 50, 54], "Chant du récif", 'bell'],
  ['Escalume Escaluche Escalumière', 'shroom', [5, 2], [110, 50, 60, 28], "Bave lumineuse", 'smoke'],
  ['Cumulin Cumulama Cumulonimbe', 'quad', [3, 7], [98, 56, 50, 54], "Averse soudaine", 'bolt'],
  ['Cervolin Cervolame Cervolong', 'drake', [7, 2], [90, 60, 44, 66], "Looping", 'vortex'],
  ['Ciraud Cirandre Ciralumière', 'quad', [0], [94, 60, 48, 54], "Mèche vive", 'beam'],
  ['Gruelin Gruelard Gruemaître', 'bird', [8, 4], [102, 58, 56, 40], "Charge levée", 'quake'],
  ['Encrelin Encrelame Encrépieuvre', 'jelly', [5, 1], [92, 62, 46, 54], "Trait de plume", 'slash'],
  ['Prismin Prismelle Prismelynx', 'quad', [6, 7], [90, 62, 46, 66], "Spectre pur", 'beam'],
  ['Cigalou Cigaluth Cigalarade', 'bug', [3, 2], [86, 60, 44, 66], "Accord frappé", 'bell'],
  ['Cadranin Cadricoq Cadransol', 'bird', [0, 7], [94, 62, 50, 56], "Midi pile", 'nova'],
  ['Morselin Morseigle Morsigloo', 'shell', [6, 1], [118, 52, 60, 28], "Défenses de banquise", 'charge'],
  ['Foretin Foretaupe Foretitan', 'quad', [4, 8], [104, 60, 58, 36], "Percée", 'charge'],
  ['Deltin Deltandre Deltacroc', 'quad', [1, 2], [108, 58, 54, 40], "Crue du delta", 'wave'],
];
const ANCIENTS2 = [
  ['Zéphyrion', 'fish', [7, 3], 'Souffle du grand ciel', 'vortex'], ['Coralys', 'drake', [1, 7], 'Couronne du récif', 'wave'], ['Mycélion', 'stag', [5, 2], 'Forêt sous la forêt', 'vines'], ['Primaflamme', 'quad', [0, 7], 'La toute première', 'nova'],
  ['Archivor', 'golem', [4, 7], 'Tome dernier', 'quake'], ['Chronolithe', 'shell', [7, 4], 'Une heure de moins', 'stars'],
];
const addFam = base => ([names, body, el, st, sig, sty], i) => { const f = base + i;
  add(`s${f}`, sig, el[0], { ...ARCH[MELEE.has(sty) ? (f % 2 ? 0 : 5) : [1, 2, 3, 4, 6, 7][f % 6]], st: sty, sig: 1 });
  names.split(' ').forEach((name, s) => { const ra = rarityOf(f), k = [1, 1.18, 1.38][s] * RARITY[ra].k; SPECIES.push({ id: SPECIES.length, name, body, elems: s === 0 && el[0] !== 8 ? [el[0]] : el, family: f, stage: s, sig: `s${f}`, base: st.map(v => Math.round(v * k)), next: s < 2 ? { lvl: [18, 42][s], to: SPECIES.length + 1 } : null, rate: [0.9, 0.6, 0.35][s] * RARITY[ra].lamp, rarity: ra, ancient: false }); }); };
const addAnc = (base, leg) => ([name, body, el, sig, sty], i) => { add(`s${base + i}`, sig, el[0], { cost: 5, min: 1, max: 5, pow: 92, aoe: 1, cd: 3, st: sty, sig: 1, big: 1 }); SPECIES.push({ id: SPECIES.length, name, body, elems: el, family: base + i, stage: 3, sig: `s${base + i}`, base: [165, 80, 76, 72], next: null, rate: i < leg ? .22 : .3, rarity: i < leg ? 4 : 5, ancient: true }); };
FAM.forEach(addFam(0)); ANCIENTS.forEach(addAnc(100, 12)); FAM2.forEach(addFam(64)); ANCIENTS2.forEach(addAnc(120, 4)); FAM3.forEach(addFam(80)); [['Aurivarn', 'drake', [7, 0], "L'aube d'or", 'nova'], ['Azurivarn', 'drake', [1, 7], 'Marée céleste', 'wave']].forEach(addAnc(SPECIES.at(-1).family + 1, 2)); FAM.push(...FAM2, ...FAM3);
// Échos du Val Perdu : des lignées qu'on croyait éteintes. Elles ne vivent que là.
const VP = [50], FAM4 = [
  ['Rugin Rugirex Rugissaure', 'golem', [0, 4], [106, 66, 54, 46], 'Mâchoire première', 'slash', VP], ['Cornillon Tricornu Tricolosse', 'quad', [4, 2], [118, 58, 66, 30], 'Charge à trois cornes', 'charge', VP], ['Plakin Plakodar Plakolithe', 'quad', [2, 4], [120, 52, 68, 26], 'Plaques de plein été', 'quake', VP],
  ['Haucou Altocou Cimacou', 'quad', [1, 2], [130, 50, 56, 28], 'Pas de géant', 'quake', VP], ['Voiloptin Voiloptère Cielorex', 'drake', [3, 0], [90, 62, 44, 68], 'Piqué du premier ciel', 'bolt', VP], ['Laineton Lainemouth Mégalaine', 'quad', [6, 4], [126, 56, 60, 26], 'Défenses du grand hiver', 'charge', VP],
  ['Nessin Nessonde Nessiarque', 'serp', [1, 5], [104, 60, 50, 52], 'Remous sans fond', 'vortex', VP], ['Sabrinou Sabrefauve Sabrempereur', 'quad', [6, 0], [94, 68, 46, 62], 'Deux lames de lune', 'slash', VP], ['Vélin Vélocrin Vélocéleste', 'bird', [3, 7], [84, 64, 42, 74], 'Course aux étoiles', 'rain', VP], ['Spiralin Spirocorne Spiroceste', 'shell', [1, 7], [110, 54, 66, 30], 'Spirale du fond des âges', 'vortex', VP]];
FAM4.forEach(addFam(130)); FAM4.forEach((f, i) => { FAM[130 + i] = f; }); [['Tyrandor', 'golem', [0, 4], 'Le premier cri', 'nova']].forEach(addAnc(145, 0)); [['Cielonyx', 'drake', [3, 7], "L'ombre sur la vallée", 'bolt']].forEach(addAnc(146, 1)); // 316 à 345, 346, 347
// Légendaires errants : ils apparaissent dans les hautes herbes, rarement, une fois les conditions réunies.
export const ERRANTS = [{ sp: 315, sceaux: 6, biomes: ['beach', 'mer', 'large', 'coral', 'drowned', 'abyss', 'cloud', 'prairie'], ou: 'près des eaux', chance: 70 }, { sp: 314, sceaux: 12, biomes: ['gold', 'desert', 'pharaon', 'canyon', 'ember', 'cloud', 'star', 'prairie'], ou: 'là où la lumière est dorée', chance: 80 }, { sp: 347, sceaux: 5, biomes: ['prehisto'], ou: 'dans le Val Perdu', chance: 60 }], errant = (p, r, rng = Math.random) => ERRANTS.find(e => p.seals.length >= e.sceaux && p.dex[e.sp] !== 2 && e.biomes.includes(REGIONS[r].biome) && rng() * e.chance < 1);
// Elian, le fils du professeur : il t'attend de ville en ville. r : où, s : sceaux nécessaires, n : nombre d'Échos.
export const ELIAN = [
  { r: 0, s: 0, n: 1, d: ["Alors c'est toi, le nouveau protégé de mon père ?", "Moi, c'est Elian. Il ne t'a pas parlé de moi ? Typique.", "J'ai pris l'Écho qui bat le tien. Exprès. On vérifie ?"], g: "Un coup de chance. Le premier l'est toujours.", p: "Dis à mon père que j'ai gagné. Ou non. Il ne posera pas la question." },
  { r: 1, s: 1, n: 3, d: ["Encore toi. Tu marches vite, pour quelqu'un qui s'arrête parler à tout le monde.", "Moi, je ne parle pas. Je gagne."], g: "Tu as appris ça où ? Pas dans ses carnets, en tout cas.", p: "Voilà. Maintenant, tu sais ce qui te manque." },
  { r: 3, s: 3, n: 3, d: ["Tu sais ce qu'il m'a offert, pour mes dix ans ? Un filet à papillons et un questionnaire.", "Prépare-toi."], g: "Mes Échos ont hésité. Ils ont vu que moi aussi.", p: "Dix-sept pages, le questionnaire. Recto verso." },
  { r: 5, s: 5, n: 3, d: ["Je me suis perdu deux jours dans cette brume. Je ne l'ai dit à personne.", "Tu le répètes, je nie. En garde !"], g: "Bon. Merci. Pour le combat, pas pour le reste.", p: "La brume, elle au moins, me laisse gagner." },
  { r: 7, s: 7, n: 5, d: ["J'ai croisé les Éteigneurs. Ils m'ont proposé une place.", "J'ai dit que je réfléchirais. Montre-moi pourquoi je devrais refuser."], g: "Tu te bats comme si quelque chose comptait. C'est agaçant. C'est bien.", p: "Alors peut-être qu'ils ont raison, eux." },
  { r: 9, s: 9, n: 5, d: ["J'ai refusé. Leur chef n'a pas aimé. Mes Échos, si.", "Cette fois, je ne joue pas contre toi. Je joue avec toi. Mais je veux gagner quand même."], g: "On aurait fait une bonne équipe, hein ?", p: "Ha ! Je le note dans ses carnets, celui-là." },
  { r: 10, s: 10, n: 5, d: ["La Citadelle. Mon père a passé vingt ans à étudier cette porte. Et c'est nous qui sommes devant.", "Le dernier avant Zarkane. Fais-moi honte ou fais-moi peur."], g: "Vas-y. Moi, je garde la porte. Personne ne passera derrière toi.", p: "Reviens quand tu veux. Je ne bouge pas." },
  { r: 17, s: 14, n: 5, d: ["Il m'a écrit. Une lettre entière, sans une seule question sur les Échos.", "J'ai dû la relire trois fois. Bon ! Assez parlé."], g: "Je vais lui répondre. Un jour. Bientôt.", p: "Tu vois, moi aussi j'ai des choses à protéger." },
  { r: 19, s: 18, n: 5, d: ["On a commencé dans la même rue, avec trois sphères sur une table. Regarde où on est.", "Un dernier combat, pour de vrai. Sans excuse."], g: "C'est toi. Ça a toujours été toi. Et tu sais quoi ? Ça me va.", p: "Il faudra qu'on recommence. Et encore. Jusqu'à ce qu'on soit vieux." }];
export const elianLa = (p, r) => { const e = ELIAN[p.elian || 0]; return !p.pick && e && e.r === r && p.seals.length >= e.s ? e : null; };
export const ANCIENT_BASE = 192, UNIQUE_BASE = 204;

export const MAX_LEVEL = 200;
export const xpNeed = l => Math.round(20 + l * 12 + l * l * 2.2);
export function learnset(sp) {
  const e = sp.elems[0], e2 = sp.elems[1], L = [[1, 'heurt'], [1, `a${e}`], [5, `f${e}`], [8, `b${e}`], [12, sp.sig], [16, `e${e}`], [22, `c${e}`], [28, `g${e}`], [34, `d${e}`], [50, `h${e}`], [60, `u${e}`], [75, `i${e}`], [110, `j${e}`], [150, `k${e}`]];
  if (e2 !== undefined) L.push([26, `a${e2}`], [30, `e${e2}`], [44, `c${e2}`], [56, `g${e2}`], [68, `h${e2}`], [90, `u${e2}`], [130, `j${e2}`], [175, `k${e2}`]); return L.sort((a, b) => a[0] - b[0]);
}
export const knownSkills = c => learnset(SPECIES[c.sp]).filter(([l]) => l <= c.lvl).map(x => x[1]);
export function autoSkills(c) { const k = knownSkills(c); if (k.length <= 6) return k; const sig = SPECIES[c.sp].sig, r = k.filter(x => x !== sig).sort((a, b) => S[b].pow - S[a].pow), cheap = r.find(x => S[x].cost === 3 && S[x].max > 1 && S[x].pow); return [...new Set([sig, cheap, ...r.filter(x => S[x].pow)])].slice(0, 6); }
export function stats(c) {
  const b = SPECIES[c.sp].base, f = 0.35 + c.lvl * 0.065, up = 1 + (c.up || 0) * 0.03, g = 0.94 + (c.gift ?? 5) * 0.012, s = b.map(v => v * f * up * g);
  return { hp: Math.round(s[0] * 1.15 + 12), atk: Math.round(s[1] + 4), def: Math.round(s[2] + 4), spd: Math.round(s[3] + 4) };
}
export const TEAM_MAX = 6, paMax = id => ({ 3: 24, 4: 14, 5: 8, 6: 5 })[SKILLS[id]?.cost] || 20; // utilisations d'une technique avant repos
export const upCost = up => 2 + up;
// Niveau de dresseur : +1 Élan de réserve tous les 5 niveaux, +0,5 % d'attaque et de PV par niveau
export const TRAINER_MAX = 60, trainerNeed = l => 60 + l * l * 14, reserveMax = l => 6 + Math.floor(l / 5), trainerBonus = l => 1 + (l - 1) * .005;

export const ITEMS = {
  lantern: { name: 'Échosphère', desc: 'Se lance sur un Écho sauvage pour le capturer. Plus il est affaibli, mieux ça marche.', price: 120, lamp: 1 }, lantern2: { name: 'Échosphère vive', desc: 'Flamme plus forte, lien plus facile.', price: 380, lamp: 1.6 }, lantern3: { name: "Échosphère d'aurore", desc: 'La meilleure flamme connue.', price: 1100, lamp: 2.6 },
  potion: { name: 'Baume', desc: 'Rend 60 PV.', price: 80, heal: 60 }, potion2: { name: 'Grand baume', desc: 'Rend 250 PV.', price: 260, heal: 250 }, potion3: { name: 'Baume royal', desc: 'Rend 900 PV.', price: 700, heal: 900 },
  spark: { name: 'Éclat de réveil', desc: 'Relève un Écho K.O. à la moitié de ses PV.', price: 400, revive: 1 }, essence: { name: 'Essence', desc: 'Sert à renforcer un Écho (+3 % par rang).', price: 300 },
};

// 25 zones, toutes avec une arène : 0 à 10 l'histoire, 11 à 15 les arènes libres, 16 à 19 le Livre II, 20 à 24 le sud ; puis 25 grottes
const Z = (name, village, biome, el, lv, g, hi, a) => ({ name, village, biome, el, lv, g, hi, a });
export const REGIONS = [
  Z('Clairval', 'Hameau de Clairval', 'prairie', [2, 3], 2, 'Dr Boom', "Mes expériences finissent toujours par un grand bruit. Reste à voir lequel de nous deux le fera !", 0),
  Z('Bois-Murmure', 'Feuillecombe', 'forest', [2, 5], 11, 'Pixar', "Dans ce bois, chaque ombre travaille pour moi. Tu as déjà perdu le chemin, non ?", 1),
  Z('Rivages de Nacre', 'Port-Nacre', 'beach', [1, 7], 21, 'Waiizy', "Détends-toi, respire l'air du large. Ensuite, la vague arrive.", 2),
  Z('Plaines de Cuivre', 'Cuivrelande', 'gold', [3, 0], 31, 'Bylkus', "Je compte jusqu'à trois. D'habitude, personne n'entend le deux.", 3),
  Z("Canyon d'Ocre", 'Roche-Ocre', 'canyon', [4, 0], 41, 'Bramss', "Ce canyon, je l'ai bâti pierre par pierre. Montre-moi ce que toi, tu sais construire.", 4),
  Z('Marais de Mirelune', 'Pontebrume', 'swamp', [5, 1], 51, 'Baji', "On ne voit pas le fond du marais. C'est là que mes Échos t'attendent.", 5),
  Z('Terres de Scorie', 'Forgecendre', 'ash', [0, 4], 61, 'Mkouz', "Ici, tout ce qui est faible a déjà fondu.", 6),
  Z('Toundra de Frimas', 'Blanchefeu', 'snow', [6, 5], 71, 'Mbouz', "Mkouz brûle, moi je gèle. Tu aurais préféré l'affronter deux fois ?", 8),
  Z('Pics de Givrefer', 'Hautefer', 'ice', [6, 8], 81, 'Vexor', "Peu de gens montent jusqu'ici. Encore moins redescendent fiers.", 9),
  Z('Lande des Orages', 'Veille-Foudre', 'storm', [3, 5], 91, 'Tyrka', "Après moi, il n'y a plus que Zarkane. Je suis ta dernière chance de faire demi-tour.", 10),
  Z('Citadelle des Étoiles', 'Citadelle', 'star', [7, 5], 102, 'Zarkane', "Dix Cercles rallumés, et te voilà. J'ai éteint les étoiles une par une. Tu seras la dernière.", 11),
  Z('Forêt Engloutie', 'Halte des Nénuphars', 'drowned', [1, 2], 26, 'Naëlis', "L'eau a tout pris, ici. Sauf moi. Elle a essayé deux fois.", null), Z('Ruines Mécaniques', 'Camp des Rouages', 'mecha', [8, 3], 36, 'Rouagor', "Mes machines ne dorment pas, ne mangent pas, et détestent perdre. Elles tiennent ça de moi.", null), Z('Jardins Suspendus', 'Belvédère', 'orchard', [2, 7], 66, 'Florane', "Une fleur a l'air fragile. Puis elle fend la pierre.", 7),
  Z('Désert de Verre', 'Oasis Claire', 'glass', [7, 4], 86, 'Mirajh', "Lequel de nous deux est le reflet ? Frappe, tu verras bien.", null), Z('Abysses Lumineux', 'Dernière Lampe', 'abyss', [1, 5], 97, 'Abyssia', "Tout finit par couler jusqu'à moi. Les bateaux, les secrets, les champions.", null),
  Z('Archipel des Nuées', 'Port-Zéphyr', 'cloud', [3, 7], 114, 'Zéphira', "Ici, on ne tombe pas : on rate le sol. Voyons si tu sais voler.", 68), Z('Récif Couronné', 'Corailbourg', 'coral', [1, 0], 126, 'Korrax', "Cent marées ont frappé ce récif. Il est toujours là. Fais mieux.", 69), Z('Vallée des Mille Chapeaux', 'Sous-Chapeau', 'fungi', [5, 2], 138, 'Mycéa', "Tout ce qui tombe ici repousse. Même les vaincus. Surtout les vaincus.", 70), Z('Cœur du Premier Feu', 'Veille-Aurore', 'ember', [0, 7], 152, 'Ashkaran', "J'ai allumé la première lampe du monde. Je vais éteindre la dernière. Assieds-toi, tu as fait un long chemin pour rien.", 71),
  ...SUD.map(([name, village, biome, el, lv, g, hi]) => Z(name, village, biome, el, lv, g, hi, null)),
];
// une grotte par zone, numérotées à la suite des zones
export const LAST = 10, ZONES = REGIONS.length, FREE = [11, 12, 13, 14, 15, 20, 21, 22, 23, 24], BOOK2 = 16, FINAL = 19, grotteDe = r => ZONES + r;
REGIONS.push(...GROTTES.map(([name, unique], zone) => { const z = REGIONS[zone], req = z.lv + 6; return { name, village: name, biome: z.biome, el: z.el, lv: req, req, zone, unique, dungeon: true }; }));
export const VAL = 2 * ZONES; REGIONS.push({ name: 'Val Perdu', village: 'Camp des Fouilleurs', biome: 'prehisto', el: [4, 2], lv: 48, req: 48, zone: 4, unique: 346, dungeon: true, val: true });
const NEED = { 11: 2, 12: 3, 13: 6, 14: 8, 15: 9, 16: 10, 17: 16, 18: 17, 19: 18, 20: 0, 21: 4, 22: 1, 23: 2, 24: 15 };
// Chapitre de l'histoire -> zone, et inversement (les arènes libres n'ont pas de chapitre)
export const chapZone = c => c <= LAST ? c : c + 5, zoneChap = r => r <= LAST ? r : r >= BOOK2 && r <= FINAL ? r - 5 : -1;
export const gateBoss = r => r === 0 || r >= ZONES ? -1 : r <= LAST ? r - 1 : NEED[r];
// Une zone s'ouvre quand la brume est levée (boss battu) et que le dresseur a le niveau demandé. Une zone déjà visitée reste ouverte.
export const tlNeed = r => { const z = REGIONS[r].dungeon ? REGIONS[r].zone : r; return z === 0 ? 1 : Math.max(2, Math.round(1 + REGIONS[z].lv / 6.2)) + (REGIONS[r].dungeon ? 1 : 0); }, sansBrume = (p, r) => { const b = gateBoss(r); return b < 0 || p.seals.includes(b); };
export const canEnter = (p, r) => REGIONS[r].dungeon ? true : sansBrume(p, r) && ((p.tl || 1) >= tlNeed(r) || !!p.visited?.includes(r));
export const RARE_TL = [1, 1, 5, 12]; // niveau de dresseur à partir duquel chaque rareté se montre dans les herbes
export const foeRank = (r, boss) => { const q = REGIONS[r].lv / 10; return Math.min(boss ? 4 : 3, Math.floor(q * .35)); };
export const regionLevel = r => [REGIONS[r].lv, REGIONS[r].lv + 5], arenaLevel = r => r === LAST ? 112 : r < LAST ? 7 + r * 10 : REGIONS[r].lv + (r === FINAL ? 13 : 8);
const stageFor = lv => lv >= 42 ? 2 : lv >= 18 ? 1 : 0;
export function wildPool(r) {
  const lv = regionLevel(r)[1], stage = stageFor(lv), el = REGIONS[r].el, out = [];
  for (const sp of SPECIES) { if (sp.ancient) continue; const zone = REGIONS[r].val ? r : REGIONS[r].dungeon ? REGIONS[r].zone : r, home = FAM[sp.family][6], fam = FAM[sp.family][2], w = home ? (home.includes(zone) ? 9 : 0) : REGIONS[r].val ? 0 : fam[0] === el[0] ? 5 : fam[0] === el[1] ? 4 : (sp.family * 7 + r * 5) % 13 < 2 ? 1 : 0; if (!w) continue; const q = w * RARITY[sp.rarity].w / 5; if (sp.stage === stage) out.push([sp.id, q * 2]); else if (sp.stage === stage - 1) out.push([sp.id, q * 1.2]); else if (REGIONS[r].val) out.push([sp.id, q]); }
  return out;
}
export const teamPool = (els, lvl) => SPECIES.filter(x => !x.ancient && x.family < 130 && els.includes(x.elems[0]) && x.stage === stageFor(lvl));
export const STARTERS = [0, 48, 93]; // Broussin, Crépitou, Lunelot

// ---------- grande histoire : 11 chapitres ----------
// k : talk, beat (combats), catch (apprivoiser), find (indices), duel (capitaine), choice (choix), boss
export const STORY = [
  { t: 'Le premier feu', s: [
    { k: 'talk', d: [['Maëlle', "Te voilà réveillé. Regarde l'horizon : cette brume n'était pas là hier. Elle a avalé les routes, et avec elles la moitié des lumières de Lumivarn."], ['Maëlle', "Je suis conteuse. Mon métier, c'est de retenir ce que les autres oublient. Et je n'ai jamais entendu parler d'une brume pareille."]] },
    { k: 'catch', n: 1, d: [['Maëlle', "Tu ne peux pas partir seul. Dans les hautes herbes vivent les Échos : des êtres nés des vieilles lumières. Affaiblis-en un, puis lance-lui une Échosphère. S'il te fait confiance, il te suivra."]] },
    { k: 'beat', n: 4, d: [['Maëlle', "Il t'a choisi, c'est bon signe. Maintenant, entraînez-vous. Un lien, ça se muscle comme un bras."]] },
    { k: 'find', n: 3, d: [['Maëlle', "Un berger dit avoir trouvé des Échosphères brisées dans la campagne. Trouve-en trois. Je veux savoir qui casse nos lumières."]] },
    { k: 'duel', n: 1, d: [['Maëlle', "Ce sceau gris gravé dans le verre... Les Éteigneurs. Je les croyais disparus. L'un d'eux rôde encore ici. Trouve-le, et fais-le parler."]], foe: 'Éteigneur Gris-de-Plomb' },
    { k: 'choice', d: [['Éteigneur Gris-de-Plomb', "Assez ! J'ai deux enfants. On me paie pour casser des lampes, pas pour mourir. Laisse-moi filer, je t'en prie."], ['Maëlle', "C'est à toi de décider."]], o: [['Le laisser rentrer chez lui', 1, "Il te fixe, incrédule, puis s'enfuit en laissant tomber sa bourse. « Je m'en souviendrai. »", { money: 250, flag: 'pardon' }], ['Le livrer au village', -1, "Les villageois l'emmènent. Son regard, en partant, n'est pas de la haine. C'est de la peur.", { lantern: 5 }]] },
    { k: 'boss', d: [['Maëlle', "Chaque boss d'arène garde un morceau de la brume. Le nôtre, c'est Dr Boom. Un génie, paraît-il. Un danger public, c'est sûr. Bats-le et la route du Bois-Murmure s'ouvrira."]] } ] },
  { t: 'Le nom que disent les arbres', s: [
    { k: 'talk', d: [['Maëlle', "Écoute. Le vent passe dans les feuilles et elles répètent toujours le même mot : Zarkane."], ['Maëlle', "C'est un nom d'homme. Un nom d'ici, même. Quelqu'un dans ce bois le connaît."]] },
    { k: 'find', n: 3, d: [['Maëlle', "Les anciens gravaient leurs souvenirs dans l'écorce. Cherche trois écorces gravées. Les arbres ont meilleure mémoire que nous."]] },
    { k: 'beat', n: 6, d: [['Maëlle', "« Zarkane, gardien de la flamme. » Gardien ? Celui qui éteint tout était donc chargé de protéger ? Continue d'avancer, les Échos d'ici deviennent nerveux."]] },
    { k: 'choice', d: [['Maëlle', "Regarde, un vieil arbre malade. Son cœur brille encore un peu. On peut lui donner une de nos Essences... ou prendre cette lumière pour la route."]], o: [["Soigner l'arbre", 1, "Une feuille neuve s'ouvre aussitôt. Le murmure du bois change de ton : on dirait un merci.", { flag: 'arbre', essence: 2 }], ['Prendre sa lumière', -1, "La lueur glisse dans ta lanterne. Derrière toi, le murmure s'arrête net.", { lantern2: 4 }]] },
    { k: 'duel', n: 1, d: [['Maëlle', "Quelqu'un nous suit depuis la clairière. Une femme, capuche grise. Va à sa rencontre avant qu'elle ne choisisse le moment."]], foe: 'Éteigneuse Sans-Bruit' },
    { k: 'catch', n: 2, d: [['Éteigneuse Sans-Bruit', "Tu te bats bien. Alors écoute : Zarkane n'est pas un monstre. C'est le seul qui ait vu ce que la lumière fait vraiment."], ['Maëlle', "Ne la laisse pas entrer dans ta tête. Renforce ton équipe, Pixar ne fait pas de cadeau."]] },
    { k: 'boss', d: [['Maëlle', "Pixar connaît chaque sentier, chaque ombre. Et il sait qui est Zarkane. Il ne parle qu'à ceux qui le battent."]] } ] },
  { t: 'Les phares muets', s: [
    { k: 'talk', d: [['Maëlle', "La mer ! Pixar t'a donc dit la vérité : Zarkane était gardien du Grand Feu, à la citadelle. Le plus haut poste qui existe."], ['Maëlle', "Ici, trois phares se sont tus en une nuit. Les pêcheurs n'osent plus sortir."]] },
    { k: 'find', n: 4, d: [['Maëlle', "Les lentilles des phares ont été démontées et jetées. Retrouve-en quatre, on pourra peut-être en rallumer un."]] },
    { k: 'beat', n: 7, d: [['Maëlle', "Beau travail. Des Échos affolés attaquent le port pendant que les pêcheurs réparent. Protège-les."]] },
    { k: 'choice', d: [['Maëlle', "Il reste assez de verre pour un seul phare. Celui du port ramènera les bateaux. Celui du cap éclairera l'île-hôpital, où il n'y a que douze malades."]], o: [['Rallumer le cap', 1, "Une lumière fragile tremble sur l'île. Le lendemain, douze lettres de remerciement arrivent au port, à la rame.", { potion2: 5, flag: 'cap' }], ['Rallumer le port', 0, "Les voiles reviennent une à une. Le marché reprend, et ta bourse s'alourdit.", { money: 1500 }]] },
    { k: 'duel', n: 1, d: [['Maëlle', "Un capitaine des Éteigneurs se vante d'avoir coupé les phares lui-même. Il attend sur la côte. Il t'attend, toi."]], foe: 'Capitaine Marée-Noire' },
    { k: 'catch', n: 2, d: [['Capitaine Marée-Noire', "Tu crois sauver des bateaux ? C'est un phare qui a guidé le feu jusqu'au village de Zarkane. Demande-lui, si tu arrives jusque-là."]] },
    { k: 'boss', d: [['Maëlle', "Un feu guidé par un phare... Waiizy a grandi sur ces plages. Il était là. Il ne dira rien tant que tu n'auras pas tenu face à ses vagues."]] } ] },
  { t: "L'éclair volé", s: [
    { k: 'talk', d: [['Maëlle', "Waiizy a fini par pleurer. Il y a douze ans, le Grand Feu a débordé. Un village entier a brûlé : Pontebrume-le-Vieux. Zarkane y avait sa famille."], ['Maëlle', "Et ici, on vole l'éclair des Plaines. Quelqu'un remplit des bocaux d'orage. Pour quoi faire ?"]] },
    { k: 'beat', n: 8, d: [['Maëlle', "Sans foudre, les Échos des plaines dépérissent ou deviennent fous. Calme-les avant qu'ils ne se blessent."]] },
    { k: 'find', n: 4, d: [['Maëlle', "Les voleurs ont laissé des bocaux pleins derrière eux. Quatre, d'après les fermiers. Attention aux doigts."]] },
    { k: 'choice', d: [['Maëlle', "Ces bocaux grondent encore. On peut rendre l'éclair au ciel. Ou le donner à ton équipe : il la rendrait bien plus forte."]], o: [["Rendre l'éclair au ciel", 1, "Le tonnerre roule jusqu'à l'horizon, comme un rire. L'herbe se redresse.", { flag: 'ciel', essence: 4 }], ["Le donner à l'équipe", -1, "Tes Échos crépitent. L'un d'eux te regarde autrement.", { up: 1 }]] },
    { k: 'duel', n: 1, d: [['Maëlle', "La voleuse en chef s'appelle Volta. On la dit plus rapide que ses propres éclairs."]], foe: 'Capitaine Volta' },
    { k: 'catch', n: 3, d: [['Capitaine Volta', "L'orage, c'est pour la machine de la citadelle. Quand elle sera pleine, plus aucun feu ne pourra naître. Nulle part. Plus de feu, plus d'incendie. C'est beau, non ?"]] },
    { k: 'boss', d: [['Maëlle', "Une machine qui empêche toute flamme... Il ne veut pas se venger. Il veut que ça n'arrive plus jamais à personne. Bylkus garde le dernier paratonnerre. Il faut passer."]] } ] },
  { t: 'Douze autour de la flamme', s: [
    { k: 'talk', d: [['Maëlle', "Ce canyon a mille ans de plus que nos histoires. Les murs racontent comment le Grand Feu est né. Viens, aide-moi à lire."]] },
    { k: 'find', n: 5, d: [['Maëlle', "La fresque est cassée. Il me manque cinq morceaux. Sans eux, je ne comprends que la moitié, et c'est toujours la mauvaise moitié."]] },
    { k: 'talk', d: [['Maëlle', "Douze silhouettes autour d'une flamme. Les Anciens. Ils n'ont pas allumé le Grand Feu : ils se sont partagé son poids, pour qu'il ne déborde jamais."], ['Maëlle', "Et puis les humains ont oublié. Un seul gardien pour tout porter... Zarkane était seul."]] },
    { k: 'beat', n: 9, d: [['Maëlle', "Les Éteigneurs veulent effacer la fresque. Tiens la position pendant que je recopie tout."]] },
    { k: 'choice', d: [['Maëlle', "J'ai la copie. Si on raconte ça partout, les gens sauront que la cité a laissé Zarkane seul. Ils seront furieux. Ou on garde le secret, et tout le monde reste calme."]], o: [['Dire la vérité', 1, "La nouvelle court de village en village. On crie, on pleure. Mais pour la première fois, on prononce son nom sans cracher.", { flag: 'verite', money: 1500 }], ['Garder le secret', -1, "Maëlle plie la copie en quatre. « D'accord. » Elle ne te parle plus de la soirée.", { lantern2: 8 }]] },
    { k: 'duel', n: 1, d: [['Maëlle', "L'homme au marteau qui cassait les murs est encore là. Arrête-le."]], foe: 'Briseur Ocre' },
    { k: 'boss', d: [['Maëlle', "Bramss a bâti cette arène de ses mains. Il dit qu'une chose solide se juge en tapant dessus. Il va donc te taper dessus."]] } ] },
  { t: 'Là où il a grandi', s: [
    { k: 'talk', d: [['Maëlle', "Pontebrume. La nouvelle. L'ancienne est sous l'eau, juste là. Zarkane a appris à marcher sur ces planches."], ['Maëlle', "Parle doucement, ici. Les gens l'ont aimé."]] },
    { k: 'find', n: 4, d: [['Maëlle', "Une vieille dame m'a parlé de lettres qu'il écrivait enfant. Le marais les a rendues, éparpillées. Retrouve-les. Ce n'est pas pour nous. C'est pour elle."]] },
    { k: 'choice', d: [['Vieille Odette', "Ses lettres... Il signait « Zak ». Il avait peur du noir, vous savez. C'est pour ça qu'il a voulu garder le feu."], ['Vieille Odette', "Gardez-en une. Ou laissez-les-moi toutes. Je suis vieille, je n'ai plus que ça."]], o: [['Tout lui laisser', 1, "Elle serre le paquet contre elle. « Si vous le voyez, dites-lui que la lampe du couloir est toujours allumée. »", { flag: 'lampe', potion3: 3 }], ['Garder une lettre', 0, "Tu glisses la plus courte dans ta veste. Quatre mots : « Je rentrerai, maman. »", { flag: 'lettre', lantern2: 6 }]] },
    { k: 'beat', n: 9, d: [['Maëlle', "La brume s'épaissit. Elle vient d'ici, du vieux village noyé. Dégage les pontons, il faut qu'on passe."]] },
    { k: 'catch', n: 3, d: [['Maëlle', "Les Échos du marais ont vu l'incendie. Certains en parlent encore, à leur manière. Gagne leur confiance."]] },
    { k: 'duel', n: 1, d: [['Maëlle', "Une femme garde les ruines noyées. Elle porte le deuil et une lame. Je crois qu'elle aussi a tout perdu cette nuit-là."]], foe: 'Veuve Grise' },
    { k: 'boss', d: [['Veuve Grise', "Il m'a tenu la main pendant que tout brûlait. Je le suivrai jusqu'au bout. Mais... va voir Baji. C'était son meilleur ami. Lui seul peut encore l'atteindre."]] } ] },
  { t: 'La nuit de l\'incendie', s: [
    { k: 'talk', d: [['Maëlle', "Baji t'a tout raconté, n'est-ce pas ? Cette nuit-là, Zarkane a demandé de l'aide au Conseil. Trois fois. Personne n'est venu."], ['Maëlle', "Ici, c'est la terre que le Grand Feu a traversée. Elle est encore chaude."]] },
    { k: 'beat', n: 10, d: [['Maëlle', "Les forgerons sont encerclés par des Échos de lave. Ouvre-leur un passage."]] },
    { k: 'find', n: 5, d: [['Maëlle', "Le registre du Conseil a brûlé ici, mais le métal garde l'empreinte des mots. Cherche cinq plaques gravées."]] },
    { k: 'choice', d: [['Maëlle', "Les plaques donnent un nom : le conseiller Aldemar. C'est lui qui a ignoré les appels. Il vit toujours. Il est riche, respecté... et il offre beaucoup pour ces plaques."]], o: [['Publier son nom', 1, "Aldemar quitte la ville le soir même, sous les huées. Ça ne rend personne. Mais c'est juste.", { flag: 'justice', essence: 6 }], ['Lui vendre les plaques', -2, "Il compte les pièces sans te regarder. Maëlle, elle, te regarde. Longtemps.", { money: 9000 }]] },
    { k: 'duel', n: 1, d: [['Maëlle', "Un Éteigneur a tout entendu. Il est furieux, et il n'a pas tort. Il t'attend près des coulées."]], foe: 'Capitaine Cendrelame' },
    { k: 'catch', n: 3, d: [['Capitaine Cendrelame', "Tu veux l'arrêter ? Alors comprends-le d'abord. Le feu n'est pas bon ou mauvais. Il est lourd. Et nous l'avons laissé le porter."]] },
    { k: 'boss', d: [['Maëlle', "Mkouz a la cicatrice de cette nuit sur tout le bras. Il ne veut pas de ta pitié. Il veut voir si tu brûles."]] } ] },
  { t: 'La dernière flamme du nord', s: [
    { k: 'talk', d: [['Maëlle', "Chaque feu éteint rallonge l'hiver. À Blanchefeu, il ne reste qu'une flamme pour trois cents personnes. Elles dorment par roulement."]] },
    { k: 'catch', n: 3, d: [['Maëlle', "Des Échos perdus errent dans la neige. Ramènes-en quelques-uns. À plusieurs, on a moins froid. Ça vaut pour tout le monde."]] },
    { k: 'find', n: 5, d: [['Maëlle', "Une caravane de bois s'est perdue dans le blizzard. Cherche ses cinq traîneaux."]] },
    { k: 'choice', d: [['Maëlle', "Sans-Bruit, l'Éteigneuse du Bois-Murmure, est couchée dans un des traîneaux. Elle a de la fièvre. Le bois suffira à peine pour les villageois."]], o: [["L'installer près du feu", 2, "Un vieil homme lui donne sa place. Au matin, elle est partie, mais un plan de la citadelle est plié sur la couverture.", { flag: 'sansbruit', lantern3: 3 }], ['La laisser à la garde', -1, "Les gardes l'emmènent dans une pièce sans feu. Tu dors mal.", { money: 4000 }]] },
    { k: 'beat', n: 11, d: [['Maëlle', "La flamme baisse. Quelque chose l'aspire de loin. Repousse les Échos d'ombre, vite."]] },
    { k: 'duel', n: 1, d: [['Maëlle', "Là, sur la crête : c'est lui qui vole la chaleur. Un siphon relié à la citadelle."]], foe: 'Siphonneur Blanc' },
    { k: 'boss', d: [['Maëlle', "La flamme tient. Mbouz la veille depuis six hivers sans dormir une nuit complète. Il te laissera passer si tu lui prouves qu'il peut enfin se reposer."]] } ] },
  { t: 'La lanterne impossible', s: [
    { k: 'talk', d: [['Maëlle', "Vexor forge une lanterne capable de traverser la brume de la citadelle. Il lui manque trois choses : du métal, du souffle, et une raison."]] },
    { k: 'find', n: 6, d: [['Maëlle', "Le métal, d'abord. Du givrefer, six éclats. Il ne se trouve que là où la foudre a frappé la glace."]] },
    { k: 'beat', n: 12, d: [['Maëlle', "Le souffle, maintenant. Les Échos des cimes ne le donnent qu'après un vrai combat. Beaucoup de vrais combats."]] },
    { k: 'choice', d: [['Maëlle', "Et la raison... Vexor te demande pourquoi tu montes là-haut. Il dit que la lanterne prendra la forme de ta réponse."]], o: [['Pour ramener Zarkane', 2, "Le verre devient clair, presque doré. Vexor hoche la tête. « Elle tiendra. Elle ne sait pas faire autrement. »", { flag: 'ramener' }], ['Pour arrêter Zarkane', -1, "Le verre vire au rouge sombre, tranchant comme une lame. « Elle tiendra », dit Vexor. « Ne la lâche pas. »", { flag: 'arreter', up: 1 }], ['Pour sauver Lumivarn', 0, "Le verre prend la couleur du soir. « Classique », dit Vexor. « Mais solide. »", { lantern3: 4 }]] },
    { k: 'duel', n: 1, d: [['Maëlle', "Les Éteigneurs savent pour la lanterne. Leur meilleure lame est montée la briser."]], foe: 'Lame-Blanche' },
    { k: 'catch', n: 3, d: [['Lame-Blanche', "Cette lumière... elle ne fait pas mal aux yeux. C'est étrange. Passe. Je n'ai rien vu."]] },
    { k: 'boss', d: [['Maëlle', "Vexor garde la lanterne sur lui pendant le combat. « Si tu la veux, viens la prendre. » Sympathique."]] } ] },
  { t: 'La dernière porte', s: [
    { k: 'talk', d: [['Maëlle', "La citadelle. On la voit enfin. Tous les éclairs volés tombent dedans, comme une pluie à l'envers."], ['Maëlle', "Je dois te dire quelque chose. J'étais apprentie au Conseil, il y a douze ans. C'est moi qui ai rangé ses lettres sans les ouvrir."]] },
    { k: 'choice', d: [['Maëlle', "J'avais seize ans. On m'a dit « c'est le gardien, il exagère ». J'aurais dû les lire. J'aurais dû crier. Voilà. Maintenant tu sais pourquoi je raconte les histoires des autres."]], o: [['« Tu étais une enfant. »', 1, "Elle essuie son visage avec sa manche. « Merci. Ça ne change rien. Mais merci. »", { flag: 'maelle', potion3: 4 }], ['« Tu aurais dû me le dire. »', -1, "« Oui », dit-elle simplement. Elle marche un peu derrière toi, à partir de là.", { essence: 6 }]] },
    { k: 'beat', n: 13, d: [['Maëlle', "L'orage rend les Échos enragés. Fraie-nous un chemin jusqu'aux piliers."]] },
    { k: 'find', n: 6, d: [['Maëlle', "Six piliers alimentent la machine. Si tu les désactives, elle ralentira."]] },
    { k: 'catch', n: 3, d: [['Maëlle', "La machine hoquette. Profites-en pour compléter ton équipe. C'est la dernière fois qu'on peut se préparer."]] },
    { k: 'duel', n: 1, d: [['Maëlle', "Le bras droit de Zarkane. Il était aussi gardien, autrefois. Son ombre est plus grande que lui."]], foe: 'Commandeur Nihil' },
    { k: 'boss', d: [['Commandeur Nihil', "Il ne dort plus. Il parle aux morts. Si tu peux... fais que ça s'arrête. D'une façon ou d'une autre."], ['Maëlle', "Tyrka garde la porte. Elle n'obéit à personne, même pas à lui. Elle veut juste savoir qui mérite d'entrer."]] } ] },
  { t: 'Le gardien', s: [
    { k: 'talk', d: [['Maëlle', "Nous y voilà. Les étoiles de la citadelle s'éteignent l'une après l'autre. La machine est presque pleine."]] },
    { k: 'beat', n: 12, d: [['Maëlle', "Les jardins grouillent d'Échos d'ombre. Ce sont ses cauchemars, je crois. Ils ont pris forme."]] },
    { k: 'find', n: 6, d: [['Maëlle', "Il y a six éclats du Grand Feu, éparpillés. Zarkane n'a pas pu les détruire. Je crois qu'une partie de lui n'a pas voulu."]] },
    { k: 'duel', n: 1, d: [['Maëlle', "Quelqu'un bloque l'escalier. C'est... c'est lui ? Non. C'est son reflet."]], foe: 'Ombre de Zarkane' },
    { k: 'choice', d: [['Ombre de Zarkane', "Il t'entendra, maintenant. Dis-moi : quand tu seras devant lui, que veux-tu lui dire ?"]], o: [['« Personne ne porte ça seul. »', 3, "L'ombre baisse la tête. Pendant une seconde, elle a le visage d'un enfant.", { flag: 'paix' }], ['« Tu vas répondre de tout. »', -3, "« Bien », souffle l'ombre. « Il attend ça depuis douze ans. »", { flag: 'chatiment' }], ['Ne rien dire', 0, "L'ombre sourit. « Lui non plus ne sait plus quoi dire. »", { lantern3: 5 }]] },
    { k: 'boss', d: [['Maëlle', "Va. Je garderai la porte. Et cette fois, je répondrai à tous les appels."]] } ] },
  { t: 'Livre II : le pont de nuages', s: [
    { k: 'talk', d: [['Maëlle', "Je croyais l'histoire finie. J'avais même écrit « fin ». Et ce matin, l'horizon à l'est s'est ouvert, comme une page collée qu'on décolle."], ['Maëlle', "Il y a des îles dans le ciel. Personne ne les a jamais racontées. Ça, ça me fait peur : j'ai lu toutes les histoires."]] },
    { k: 'find', n: 5, d: [['Maëlle', "Les gens d'ici attachent leurs souvenirs à des rubans. Cinq se sont détachés. Je veux savoir ce qu'ils se rappellent, eux."]] },
    { k: 'beat', n: 10, d: [['Maëlle', "« Avant la flamme, il y avait une flamme. » Tous les rubans disent la même chose. Le Grand Feu ne serait donc qu'une braise... Attention, le vent tourne, et les Échos avec lui."]] },
    { k: 'choice', d: [['Passeur des Nuées', "Le pont ne porte plus qu'un seul poids lourd. Mes vivres pour l'hiver, ou ta réserve d'Échosphères. L'autre reste ici."]], o: [['Laisser passer les vivres', 1, "Tu traverses les mains vides. De l'autre côté, trente enfants te tendent un bol de soupe.", { flag: 'nuees', essence: 10 }], ['Garder tes affaires', -1, "Il hoche la tête, sans colère. « On se serrera. » Tu entends encore craquer le pont.", { lantern3: 8 }]] },
    { k: 'duel', n: 1, d: [['Maëlle', "Un homme en gris nous observe, mais ce n'est pas un Éteigneur : sa cape est brûlée, pas teinte. Va lui parler. Avec les poings s'il le faut."]], foe: 'Éteigneur de Cendre Talo' },
    { k: 'catch', n: 3, d: [['Éteigneur de Cendre Talo', "Zarkane voulait éteindre pour que personne ne souffre. Mon maître, lui, veut brûler ce qui reste pour tout recommencer. Il s'appelle Ashkaran. Il était là le premier jour."], ['Maëlle', "Le premier jour... de quoi ? Prépare ton équipe. Je crois que je ne veux pas entendre la réponse."]] },
    { k: 'boss', d: [['Maëlle', "Zéphira tient les vents. Sans elle, pas de descente vers la mer de corail. Elle dit qu'elle n'ouvre qu'à ceux qui n'ont pas peur de tomber."]] } ] },
  { t: 'Ce que la mer a gardé', s: [
    { k: 'talk', d: [['Maëlle', "Une ville de corail, encore habitée. Les vieux d'ici chantent en travaillant. Écoute les paroles : ce sont mes contes. Mot pour mot."], ['Maëlle', "Je ne les ai jamais racontés ici. Je ne suis jamais venue ici."]] },
    { k: 'find', n: 5, d: [['Maëlle', "Il y a des tablettes sous le sable, plus vieilles que la ville. Cinq. Je sais exactement où elles sont. Ne me demande pas comment."]] },
    { k: 'beat', n: 11, d: [['Maëlle', "« Elle raconte, et le feu se souvient. » C'est une femme, sur la gravure. Elle a mon bâton. ... Occupe-toi des Échos, tu veux ? J'ai besoin d'une minute."]] },
    { k: 'choice', d: [['Maëlle', "La dernière tablette dit qui je suis. Je l'ai lue. Je peux te le dire, ou la rendre à la mer et rester seulement Maëlle. Qu'est-ce que tu ferais ?"]], o: [["Lui dire de garder son secret", 1, "Elle lance la pierre très loin. « Merci. Je te le dirai quand je saurai comment. » Elle rit, pour la première fois depuis des jours.", { flag: 'secret', potion3: 8 }], ['Lui demander la vérité', 0, "« Je suis un Écho. Le tout premier, né de la première histoire racontée autour du Premier Feu. » Elle regarde ses mains. « Ça explique pour la soupe. Je n'ai jamais faim. »", { flag: 'echo', essence: 12 }]] },
    { k: 'catch', n: 4, d: [['Maëlle', "Les Échos du récif me suivent partout depuis hier. Ils me reconnaissent. Apprivoise ceux qui veulent, avant que les hommes de cendre ne le fassent."]] },
    { k: 'duel', n: 1, d: [['Maëlle', "Une lame-sœur d'Ashkaran bloque la passe. Elle brûle les bateaux au port, un par un, en comptant à voix haute."]], foe: 'Lame-Sœur Isandre' },
    { k: 'boss', d: [['Lame-Sœur Isandre', "Il t'attend. Il attend surtout la conteuse. Sans elle, il ne peut pas effacer le monde : il ne sait plus comment l'histoire commence."], ['Maëlle', "Korrax garde la route des profondeurs. On passe. Et personne ne m'effacera, c'est clair ?"]] } ] },
  { t: 'La forêt sous la forêt', s: [
    { k: 'talk', d: [['Maëlle', "Tout pousse la tête en bas, ici. Les champignons mangent ce qui est mort et en font de la lumière. C'est le contraire d'Ashkaran."], ['Maëlle', "Lui veut tout brûler pour que ce soit propre. Ici, rien n'est propre, et tout recommence quand même."]] },
    { k: 'beat', n: 12, d: [['Maëlle', "Des foyers de cendre ont été allumés sous les racines. Les Échos paniquent. Tiens-les loin du village."]] },
    { k: 'find', n: 6, d: [['Maëlle', "Six spores anciennes peuvent étouffer les foyers sans rien tuer. Elles brillent quand on leur parle. Parle-leur. Si, si."]] },
    { k: 'choice', d: [['Vieux Morillon', "On a attrapé celui qui a mis le feu. Seize ans, et il tremble. Chez nous, on rend ce qu'on a pris : il devrait rester et replanter. Certains préfèrent le chasser dans la brume."]], o: [['Le faire rester et replanter', 1, "Il prend la bêche sans lever les yeux. Le soir, quelqu'un pose une couverture à côté de lui.", { flag: 'bouture', essence: 12 }], ['Le chasser', -1, "Il part. On entend longtemps ses pas. Le village dort mal, cette nuit-là.", { money: 9000 }]] },
    { k: 'catch', n: 4, d: [['Maëlle', "Le mycélium relie tout, d'un bout à l'autre de la vallée. Les Échos d'ici savent déjà ton nom. Choisis ceux qui marcheront avec toi jusqu'au bout."]] },
    { k: 'duel', n: 1, d: [['Maëlle', "Le bras droit d'Ashkaran est au centre de la vallée. Il porte un masque de braise. Il dit que tu l'as déjà rencontré."]], foe: "Briseur d'Aube Kaël" },
    { k: 'boss', d: [["Briseur d'Aube Kaël", "Tu m'as laissé partir, ou tu m'as livré, là-bas, à Clairval. Ça n'a rien changé : il n'y avait plus rien pour moi. Lui, il m'a promis un monde neuf."], ['Maëlle', "Un monde neuf, avec les gens d'avant en moins. ... Viens. Mycéa nous ouvrira la dernière porte."]] } ] },
  { t: 'La première lampe', s: [
    { k: 'talk', d: [['Maëlle', "C'est ici que je suis née. Il y avait un feu, douze bêtes, et un homme qui avait peur de la nuit. Il m'a demandé une histoire. J'ai commencé par « il était une fois »."], ['Maëlle', "Cet homme, c'était Ashkaran."]] },
    { k: 'find', n: 6, d: [['Maëlle', "Il a cassé la première lampe en six morceaux. Si on la répare, il sera obligé de regarder ce qu'il a aimé. Aide-moi."]] },
    { k: 'beat', n: 14, d: [['Maëlle', "Le ciel devient blanc. Il a commencé à brûler les bords du monde. Repousse ses Échos, je recolle."]] },
    { k: 'catch', n: 3, d: [['Maëlle', "Encore quelques lumières avec nous. Pas pour la force. Pour qu'il voie combien on est."]] },
    { k: 'duel', n: 1, d: [['Maëlle', "Quelqu'un garde l'escalier. Une ombre que tu connais. Elle ne veut pas se battre, elle veut être sûre de toi."]], foe: 'Ombre de Zarkane' },
    { k: 'choice', d: [['Ombre de Zarkane', "J'ai voulu sauver les gens de la lumière. Il veut sauver la lumière des gens. On a tort pareil. Quand tu seras en haut, que feras-tu de lui ?"]], o: [['Lui raconter la suite', 1, "« Une histoire, donc. » L'ombre sourit, et s'écarte. « C'est tout ce qu'il a jamais demandé. »", { flag: 'suite', lantern3: 10 }], ["L'arrêter, quoi qu'il en coûte", -1, "« Alors dépêche-toi. Avant d'y prendre goût. » L'ombre se défait dans l'air chaud.", { up: 1 }]] },
    { k: 'boss', d: [['Maëlle', "Voilà la lampe. Elle fuit un peu. Comme moi."], ['Maëlle', "Quoi qu'il arrive là-haut, j'ai adoré cette histoire. C'est la première que je n'ai pas racontée toute seule."]] } ] },
];
export const ENDINGS = {
  aube: ["L'aube partagée", "La machine s'arrête. Zarkane tombe à genoux, et tu t'assieds à côté de lui. « J'ai demandé de l'aide trois fois », dit-il. « La quatrième, c'était la bonne. » Douze Anciens se posent autour du Grand Feu et reprennent leur part. Plus personne ne le portera seul. À Pontebrume, dans un couloir, une lampe est toujours allumée."],
  crepuscule: ["Le long crépuscule", "La machine s'arrête, et le Grand Feu respire à nouveau. Zarkane part sans un mot, sa capuche sur la tête. On dit qu'il marche encore, de village en village, et qu'il rallume les lampes éteintes, toujours la nuit, pour que personne ne le remercie."],
  braise: ["Le prix de la braise", "La machine explose, et la citadelle avec elle. Zarkane ne s'enfuit pas. Le Grand Feu brûle plus haut que jamais et le peuple t'acclame. On te nomme gardien. Le soir, seul là-haut, tu sens son poids pour la première fois. Tu commences une lettre : « À l'aide. »"],
};
// Fins du Livre II
export const ENDINGS2 = {
  aube: ["Il était encore une fois", "Ashkaran pose sa couronne. Maëlle s'assied près de lui, allume la petite lampe recollée, et raconte : toi, le berger, le phare, les douze malades, la couverture dans la vallée. Il écoute jusqu'au matin. « Et après ? », demande-t-il enfin, d'une voix d'enfant. Maëlle te regarde. « Après, ça dépend d'eux. » Le Premier Feu se remet à danser."],
  crepuscule: ["La conteuse et le veilleur", "Ashkaran s'éteint doucement, comme une bougie au bout d'une longue soirée. Maëlle garde la lampe. Elle la posera chaque nuit dans un village différent, et il y aura toujours quelqu'un pour s'asseoir autour. Parfois, au fond, un homme en capuche écoute aussi."],
  braise: ["Le dernier mot", "Ashkaran tombe, et le Premier Feu cherche un nouveau maître. Il te choisit. Maëlle pose la main sur ton épaule, et sa main est un peu transparente. « Ne me laisse pas devenir une histoire qu'on a oubliée. » Tu promets. Il faudra tenir cette promesse très, très longtemps."],
};
export const endingOf = axis => axis >= 6 ? 'aube' : axis <= -3 ? 'braise' : 'crepuscule';
export const CHAPTER_END = ["Dr Boom éclate de rire, couvert de suie. La brume se déchire à l'est.", "Pixar retire sa capuche. « Zarkane gardait le Grand Feu. C'était le meilleur d'entre nous. »", "Waiizy regarde la mer. « J'ai vu le village brûler depuis cette plage. J'avais un bateau. Je n'ai pas bougé. »", "Bylkus pose son gant. « Trois. » Il sourit. « Tu es le premier à l'entendre. »", "Bramss passe la main sur une fissure de son arène. « Solide. Toi aussi. »", "Baji dénoue son masque. « Dis-lui que je suis désolé. Dis-lui que je suis encore là. »", "Mkouz te montre sa cicatrice. « J'ai tiré son fils du feu. Trop tard. Il ne me l'a jamais reproché. »", "Mbouz s'endort debout avant la fin de sa phrase. On le couvre.", "Vexor te tend la lanterne. Elle est tiède, comme une main.", "Tyrka ouvre la porte. « Il est tout en haut. Prends ton temps. Lui n'en a plus. »", "Zarkane regarde ses mains. « Elles sont chaudes. J'avais oublié. » Loin à l'est, l'horizon se fend.", "Zéphira éclate de rire, décoiffée. « Tu es tombé trois fois et tu t'es relevé quatre. Les vents sont à toi. »", "Korrax plante son trident dans le sable. « Le récif tiendra sans moi, un moment. Va. »", "Mycéa te glisse une spore dans la poche. « Pour planter. Après. Il y a toujours un après. »"];

// ---------- quêtes annexes : [habitant, titre, type, nombre, demande, merci] ----------
const SIDE = [
  [['Berger Colin', 'Les herbes agitées', 'beat', 5, "Mes moutons refusent de sortir. Les Échos des hautes herbes sont trop nerveux. Tu peux en calmer cinq ?", "Ils broutent déjà ! Enfin, surtout mes salades, mais ils broutent."], ['Petite Noé', 'Mon premier carnet', 'catch', 2, "Je dessine tous les Échos du monde ! J'en ai zéro. Tu m'en montres deux ?", "Celui-là a l'air gentil. Celui-là a l'air d'avoir mangé ma gomme."], ['Mamie Roselyne', 'Les boutons perdus', 'find', 3, "Mon gilet a perdu trois boutons en forme d'étoile. Je sais, c'est ridicule. C'était un cadeau.", "Oh. Oh, tu les as tous. Viens, j'ai fait une soupe."], ['Facteur Ulysse', 'Le courrier en retard', 'beat', 8, "Je livre à pied depuis la brume. Dégage-moi la route et je te donne ma prime.", "Cent douze lettres de retard. J'attaque !"]],
  [['Bûcheronne Ida', 'Pas ce chêne-là', 'beat', 7, "Je dois marquer les arbres à garder, pas à couper. Mais on me mord. Un peu d'aide ?", "Trois cents ans, celui-là. Il nous enterrera tous, et tant mieux."], ['Apiculteur Jonas', 'Le miel de minuit', 'find', 4, "Mes ruches se sont envolées. Littéralement. Cherche quatre rayons tombés.", "Du miel d'ombre. Goûte. Non ? Tant pis, j'en ai deux fois plus."], ['Sœur Blanche', 'Les voix douces', 'catch', 3, "Les Échos du bois chantent faux, ces temps-ci. Apprivoises-en trois, je leur apprendrai.", "Écoute-les ! C'est affreux. C'est merveilleux."], ['Chasseur Abel', 'Ranger son arc', 'beat', 10, "J'ai promis à ma fille d'arrêter la chasse. Mais le bois doit rester sûr. Prends le relais ?", "Elle a accroché mon arc au mur, avec des fleurs dedans."]],
  [['Pêcheuse Soizic', 'Filets troués', 'beat', 8, "Ils mordent, mais pas à l'hameçon : au filet ! Calme-les, qu'on mange ce soir.", "Douze sardines et une botte. C'est un début."], ['Collectionneur Basile', 'Sept couleurs de nacre', 'find', 4, "Il me manque quatre coquillages pour finir l'œuvre de ma vie. C'est un cadre photo.", "Le voilà, fini. Je n'ai plus qu'à trouver une photo."], ['Enfant du phare', 'Un ami pour la nuit', 'catch', 3, "Papa garde le phare et moi je garde papa. On aimerait bien de la compagnie.", "On les a mis en rond autour de la lampe. Personne n'a plus peur."], ['Capitaine Ardent', 'Le bateau têtu', 'find', 5, "Mon bateau ne coule pas, il boude. Il lui faut cinq planches neuves.", "Il flotte ! Ne le regarde pas trop, il est timide."]],
  [['Fermier Anatole', 'La moisson électrique', 'beat', 8, "Mon blé me met des coups de jus. Tu veux bien discuter avec les responsables ?", "J'ai fait du pain. Il est un peu... vivant."], ['Inventrice Lise', 'Le cerf-volant', 'find', 4, "J'étudie la foudre avec un cerf-volant. Il est en quatre morceaux. Moi aussi, presque.", "Cette fois, j'ai mis une ficelle plus longue. Et un testament."], ['Gardien Tobie', 'Éclairer la route', 'catch', 3, "Trois Échos lumineux suffiraient pour que les voyageurs arrivent entiers.", "On dirait une rivière d'étoiles. Les gens font un détour exprès."], ['Musicienne Oriane', 'Le bon rythme', 'beat', 12, "Je compose au rythme des combats. Il me manque le refrain. Bats-toi, j'écoute.", "Poum, tac, aïe. C'est parfait."]],
  [['Archéologue Maud', 'Poussière et patience', 'find', 5, "Cinq tessons et je reconstitue un vase vieux de mille ans. Ou un très vieux pot de chambre.", "C'était un pot de chambre. Je suis ravie."], ['Guide Ismaël', 'Le pont suspendu', 'beat', 9, "Ils ont fait leur nid sur mon pont. Je suis attaché à eux, mais surtout à ma vie.", "Premier voyageur depuis un mois ! Il a vomi. C'est normal."], ['Potier Silas', "L'argile parfaite", 'find', 4, "La bonne argile se cache là où le soleil ne va pas. Quatre mottes, s'il te plaît.", "Tiens, un bol. Il penche. Comme ça, tu penseras à moi."], ['Petite Yara', "L'écho de l'écho", 'catch', 4, "Si je crie, le canyon répond. Mais il ne joue pas avec moi. Trouve-moi quelqu'un qui joue !", "On a fait une partie de cache-cache. J'en cherche encore un."]],
  [['Passeur Gaspard', 'Traversée calme', 'beat', 9, "On tape sous ma barque la nuit. Trois petits coups. Je n'aime pas être poli avec ça.", "Plus un bruit. Maintenant, c'est ça qui m'inquiète."], ['Herboriste Selma', 'Infusion du soir', 'find', 5, "Cinq racines de mirelune contre les mauvais rêves. Tout le village en a besoin.", "Bois. Tu rêveras d'un chat. Tout le monde rêve du même chat."], ['Fossoyeur Luc', 'Une lanterne par nom', 'find', 6, "J'ai une lampe pour chaque nom du vieux village. Le vent m'en a pris six.", "Quatre-vingt-trois. Elles y sont toutes. Merci pour eux."], ['Fillette Mina', 'Le crapaud prince', 'catch', 4, "L'un d'eux est un prince, c'est sûr. Attrape-les, je m'occupe des bisous.", "Aucun prince. Mais j'ai quatre meilleurs amis."]],
  [['Forgeronne Brune', 'Le marteau froid', 'beat', 10, "Ma forge s'est éteinte, et des Échos dorment dedans. Réveille-les ailleurs.", "Elle ronronne à nouveau. La forge. Enfin, eux aussi."], ['Mineur Osmond', 'Lampes de fond', 'find', 5, "Cinq camarades ont laissé leur lampe en fuyant. Ils disent que ça porte malheur.", "Chacun a repris la sienne. Personne n'a parlé. C'était bien."], ['Cuisinière Perle', 'Piment de lave', 'find', 4, "Ma recette demande quatre piments de lave. Et un extincteur. J'ai l'extincteur.", "Goûte ! ... Respire. Voilà. Encore ?"], ['Vétéran Hector', 'Encore un tour', 'beat', 14, "J'étais le meilleur, autrefois. Mes genoux disent non. Montre-moi que l'art se perd pas.", "Magnifique. Mes genoux t'applaudissent."]],
  [['Trappeuse Inga', 'Traces fraîches', 'beat', 11, "Quelque chose tourne autour du village. Beaucoup de quelque chose.", "Ils ne chassaient pas. Ils avaient froid. On leur a laissé la grange."], ['Conteur Ivar', "Les mots gelés", 'find', 5, "Il fait si froid que mes histoires gèlent en l'air. Cinq sont tombées dehors.", "« Il était une fois... » Ah, celle-là ! Je la cherchais depuis l'hiver dernier."], ['Tricoteuse Elsa', "L'écharpe collective", 'find', 6, "Une écharpe pour tout le village. Il me manque six pelotes et un peu de bon sens.", "Deux kilomètres de long. Viens, il reste un bout."], ['Orphelin Nils', 'Une grande famille', 'catch', 4, "On m'a dit qu'une famille, ça se choisit. Alors j'en choisis une avec des poils.", "On dort en tas. C'est la meilleure nuit de ma vie."]],
  [['Alpiniste Greta', 'Le sommet tranquille', 'beat', 12, "J'ai planté onze drapeaux. Ils en ont mangé onze. Aide-moi pour le douzième.", "Il tient ! Oh. Non. Il ne tient plus. Mais quelle vue."], ['Horlogère Nell', 'Temps suspendu', 'find', 5, "Ma grande horloge a gelé à minuit moins une. Il me faut cinq rouages.", "Dong. Minuit. Enfin. J'attendais d'aller me coucher depuis mars."], ['Ermite Sven', 'Le silence, enfin', 'beat', 15, "Je suis venu ici pour le calme. LE CALME. Tu vois ?", "... ... ... Merci."], ['Sculptrice Anouk', 'Modèles vivants', 'catch', 4, "Je sculpte la glace, mais mes modèles bougent. Trouve-m'en qui posent.", "Celui-ci pose très bien. Il dort, en fait."]],
  [['Veilleur Edmond', 'Ne pas fermer l\'œil', 'beat', 13, "Trois nuits que je tiens la porte du village. Une heure de sommeil, c'est tout ce que je demande.", "J'ai dormi onze heures. Le village est toujours là. Incroyable."], ['Chercheuse Alma', 'Mesurer la foudre', 'find', 6, "Six capteurs sont tombés. Ils sont chers. Moi, je suis remplaçable, m'a dit mon patron.", "Les mesures sont folles : l'orage a un cœur qui bat."], ['Barde Lucien', 'La ballade du tonnerre', 'catch', 4, "Il me faut quatre chanteurs qui n'ont pas peur du tonnerre.", "Le public a pleuré. De peur, surtout. Mais il a pleuré."], ['Jeune Milo', "Comme un grand", 'beat', 16, "Un jour, je serai dresseur. Montre-moi comment on fait, je prends des notes.", "Page un : « Ne jamais abandonner. » Page deux : « Manger avant. »"]],
  [['Astronome Io', 'Les étoiles comptées', 'find', 6, "Il manque six étoiles à mon registre. Elles sont tombées dans le jardin. Oui, je sais.", "Mille deux cent quatre. Le compte est bon. Je peux dormir."], ['Gardien repenti', 'Ce qui reste', 'beat', 16, "J'ai éteint cent lampes pour lui. Aide-moi à en protéger une.", "Elle brûle encore. Ça ne répare rien. Mais elle brûle."], ['Servante Lou', 'Le bal des ombres', 'catch', 5, "Avant, on dansait ici. Ramène-moi cinq cavaliers, peu importe le nombre de pattes.", "Un, deux, trois, un, deux, aïe, trois."], ['Jardinier Clovis', 'La rose de minuit', 'find', 5, "Elle ne fleurit que si cinq lucioles la regardent. Elle est comme ça.", "La voilà. Chut. Elle est susceptible."]],
  [['Plongeuse Nérée', 'Sous les nénuphars', 'find', 4, "La bibliothèque du vieux village a flotté jusqu'ici. Sauve quatre livres.", "Ils sèchent. Chapitre trois est un poisson, maintenant."], ['Grenouilleur Théo', 'Chorale du soir', 'catch', 3, "Il manque trois voix à ma chorale. Le « coâ » est facultatif.", "Applaudissements ! Personne n'est venu, mais applaudissements !"], ['Passeuse Lyne', "L'eau trouble", 'beat', 8, "L'eau bout de colère. Calme ceux du fond.", "On voit le fond. Il y a une maison. Il y a de la lumière dedans."], ['Vieux Marin', 'Une dernière ancre', 'find', 5, "J'ai jeté cinq ancres dans ma vie. J'aimerais les revoir avant de partir.", "Elles sont plus petites que dans mes souvenirs. Comme tout."]],
  [['Mécano Rita', 'Pièces détachées', 'find', 5, "Je répare un Écho-machine. Il lui manque cinq boulons. Ou une âme. Je commence par les boulons.", "Il a cligné des yeux ! Tu as vu ? IL A CLIGNÉ DES YEUX !"], ['Unité 7', 'Erreur de calcul', 'beat', 9, "Bip. Neuf unités hostiles détectées. Cette unité a... peur. Cette unité ignore ce que c'est.", "Bip. Peur : effacée. Nouveau fichier : ami."], ['Ferrailleur Gus', 'Or ou laiton', 'find', 4, "Tout ce qui brille n'est pas or. Mais ramène quand même, on verra.", "Laiton, laiton, laiton... et une cuillère. J'adore cette cuillère."], ['Ingénieure Zoé', 'Machines en liberté', 'catch', 3, "On les a construites puis oubliées. Offre-leur une Échosphère, pas un placard.", "Elle a mis une fleur sur son moteur. Toute seule."]],
  [['Jardinière Fleur', 'Racines en l\'air', 'find', 5, "Les jardins flottent, les graines aussi. Attrapes-en cinq avant le vent.", "Dans dix ans, ici, il y aura de l'ombre. Reviens voir."], ['Peintre Hugo', 'Le rose exact', 'find', 4, "J'ai peint ce cerisier trois cents fois. Il me manque quatre pigments.", "C'est ça. C'est exactement ça. ... Je recommence demain."], ['Nuagier Paul', 'Troupeau céleste', 'catch', 4, "Je garde les nuages. Ils sont gentils, mais il me faudrait des chiens. Ou ce que tu as.", "Ils ont rassemblé un orage. Un tout petit. Je l'ai gardé."], ['Dame Églantine', 'Thé dérangé', 'beat', 11, "On ne peut plus prendre le thé sans qu'un Écho plonge dans la théière.", "Silence. Porcelaine. Biscuit. La civilisation."]],
  [['Souffleur Karim', 'Sable chantant', 'find', 6, "Le verre garde les sons. Il me faut six éclats qui chantent juste.", "Écoute : c'est la voix de ma mère. Elle me dit de me couvrir."], ['Nomade Safia', 'Étoiles de route', 'beat', 13, "Ma caravane suit les étoiles. Des Échos suivent ma caravane.", "Nous partons ce soir. Il y a une place, si un jour tu es fatigué."], ['Opticien Rémi', 'Voir double', 'catch', 4, "Je crois voir des Échos à deux têtes. C'est eux, ou mes lunettes ?", "Une seule tête chacun. C'était les lunettes."], ['Chamelier Idir', "L'oasis disparue", 'find', 5, "L'oasis bouge. Cinq bornes la retenaient. Retrouve-les.", "Elle est revenue. Elle fait semblant de rien."]],
  [['Lampiste Oona', 'Dernière lampe', 'beat', 15, "Si ma lampe s'éteint, plus personne ne remonte. Tiens le noir à distance.", "Elle brûle. Alors on existe encore."], ['Cartographe Vern', 'Le fond du fond', 'find', 6, "Six balises et ma carte sera finie. J'y travaille depuis trente ans.", "Fini. ... Et maintenant, je fais quoi ?"], ['Voix sans visage', 'Ce qui brille en bas', 'catch', 5, "N'aie pas peur. Montre-moi la surface, à travers leurs yeux.", "Alors c'est ça, le vent. Merci."], ['Scaphandrier Elio', 'Remonter', 'find', 5, "J'ai cinq bouteilles d'air perdues, et un ami qui attend en bas.", "On remonte. Tous les deux. À la surface, c'est moi qui paie."]],
  [['Cerf-voliste Ambre', 'Fil à la patte', 'find', 5, "Cinq cerfs-volants ont cassé leur fil. Ils boudent dans les arbres. Parle-leur gentiment.", "Ils sont revenus tout seuls derrière toi. Tu dois sentir bon le vent."], ['Gardien des vents Orso', 'Courant contraire', 'beat', 14, "Les Échos soufflent tous en même temps. On ne peut plus étendre une chemise.", "Une brise. Une vraie petite brise. Je vais pleurer."], ['Postière Alizée', 'Colis volants', 'find', 6, "Je livre par nuage. Les nuages lâchent tout. Six colis, si tu lèves la tête. Enfin, si tu la baisses.", "Celui-ci était pour toi, en fait. C'est une écharpe."], ['Petit Célestin', 'Toucher le ciel', 'catch', 4, "Papa dit que le ciel, c'est juste de l'air. Trouve-moi quatre preuves que non !", "Je leur ai donné des noms. Papa a donné sa chaise."]],
  [['Cantatrice Marina', 'Les voix du récif', 'catch', 4, "Il me manque quatre choristes. Aquatiques de préférence, justes si possible.", "Ils chantent faux, mais en mesure. C'est déjà un style."], ['Maçon Récif', 'Une ville qui pousse', 'find', 6, "Ici, on ne bâtit pas, on bouture. Six branches vivantes et j'ai une école.", "Classe unique, vue sur mer. Les poissons distraient les élèves."], ['Gardienne Thalie', 'Marée haute', 'beat', 15, "La marée amène les Échos, et elle ne les remporte pas. Un coup de main ?", "Merci. J'ai compté les vagues toute la nuit. Il y en a beaucoup."], ['Vieux Plongeur Timon', 'La perle ordinaire', 'find', 5, "J'ai offert une perle à ma femme il y a cinquante ans. Elle en a perdu cinq depuis. Ne lui dis pas que je sais.", "Elle a fait semblant d'être surprise. Moi aussi. On est bien assortis."]],
  [['Mycologue Agathe', 'Comestible ou presque', 'find', 6, "Six spécimens inconnus. Je les goûte, tu notes. S'il te plaît, note vite.", "Le quatrième voit l'avenir. Il paraît que tu vas marcher encore longtemps."], ['Conteur Spore', "L'histoire qui repousse", 'catch', 5, "Je commence une histoire, la vallée la finit. Amène-moi des oreilles neuves.", "Ils ont applaudi avec les antennes. Meilleur public de ma vie."], ['Jardinier Humus', 'Ce qui mange le bois mort', 'beat', 15, "Ils dévorent les vivants aussi, maintenant. Explique-leur la différence.", "Ils ont compris. L'un d'eux s'est excusé auprès d'un tronc."], ['Petite Girolle', 'Cache-cache sans fin', 'find', 7, "J'ai trop bien caché mes sept billes. Je suis très forte. C'est un problème.", "Sept ! Je vais les recacher. Ailleurs. Mieux."]],
  [['Veilleuse Aube', 'Garder la nuit', 'beat', 18, "Il n'y a plus de nuit, ici. Les gens n'arrivent plus à dormir. Calme les plus brillants.", "J'ai vu une étoile. Une seule. J'ai réveillé tout le monde pour la montrer."], ['Forgeron Brasier', "L'enclume du début", 'find', 6, "Mon enclume a servi à faire le premier clou du monde. Il me manque six éclats pour la réparer.", "Le deuxième clou du monde. Tiens, il est pour toi."], ['Ancienne Éteigneuse', 'Rallumer', 'find', 7, "J'en ai éteint mille. Je voudrais en rallumer sept avant de me reposer.", "Sept petites lampes. De loin, on dirait que quelqu'un rentre à la maison."], ['Enfant du Matin', 'Un nom pour chacun', 'catch', 5, "Les Échos d'ici n'ont pas encore de nom. Ils sont trop neufs. On leur en donne un ?", "Celui-là s'appelle Encore. Celui-là s'appelle Peut-être. Et lui, c'est Gérard."]],
];
SIDE.push(...SIDE3);
export const QUESTS = [];
SIDE.forEach((l, r) => {
  const t = r < 2 ? 'lantern' : [2, 3, 4, 5, 6, 11, 12].includes(r) ? 'lantern2' : 'lantern3', po = t === 'lantern' ? 'potion' : t === 'lantern2' ? 'potion2' : 'potion3', lv = REGIONS[r].lv;
  l.forEach(([who, title, kind, n, text, thanks], i) => QUESTS.push({ id: `${r}s${i}`, r, i, who, kind, n, title, text, thanks, reward: { money: 120 + lv * 26 + n * 12, ...[{ [t]: 4 }, { [po]: 4 }, { essence: 3 + Math.floor(lv / 20) }, { [t]: 3, essence: 3 + Math.floor(lv / 15) }][i] } }));
  // la suite : chaque habitant confie une livraison pour le suivant, une fois le sceau de la zone gagné
  l.forEach(([who], i) => { const b = (i + 1) % 4, v = livraison(r, i, who, l[b][0]); QUESTS.push({ id: `${r}p${i}`, r, i, who, kind: 'porte', n: 1, vers: b, chez: l[b][0], apres: `${r}s${i}`, ...v, reward: { money: 200 + lv * 30, essence: 2 + Math.floor(lv / 25), [po]: 2 } }); });
  if (REGIONS[r].a !== null) QUESTS.push({ id: `${r}c`, r, i: 4, who: 'Ermite Théobald', kind: 'ancient', n: 3, title: `L'Ancien de ${REGIONS[r].name}`, text: `Un Ancien dort ici : ${SPECIES[ANCIENT_BASE + REGIONS[r].a].name}. Trouve trois fragments lumineux, bats le boss de la zone, puis présente-toi à l'autel.`, thanks: "Il t'a regardé dans les yeux. Il ne fait jamais ça.", reward: { lantern3: 2, essence: 8 } });
});
// ---------- rencontres ----------
export const ROAMERS = ['Éteigneur en maraude', 'Bandit des sentiers', 'Duelliste errante', 'Dresseur jaloux', 'Brigande masquée', 'Ancien champion'];
export const ROAM_SAY = ["Halte ! Cette route a un péage. Il se paie en coups.", "Jolis Échos. Ils seraient mieux chez moi.", "Enfin quelqu'un à ma taille ! En garde !", "Tu me marches sur l'ombre. On règle ça maintenant.", "On offre une prime pour toi. Rien de personnel.", "Un petit combat ? Je ne demande pas, en fait."];
export const GIFT_SAY = [['Voyageuse au sac trop plein', "J'ai trop marché et trop ramassé. Tiens, prends ça, mon dos te remercie."], ['Vieux monsieur pressé', "Je n'en aurai plus besoin là où je vais. Chez ma sœur. Elle a déjà tout."], ['Petite marchande', "C'est gratuit aujourd'hui ! Demain aussi, mais ne le dis pas."], ['Pèlerin silencieux', "Il te tend un paquet, s'incline, et repart sans un mot."]];
export const PACTS = [
  { who: 'Mage aux sept bagues', d: "Je vois ton équipe. Ordinaire. Je peux brasser ses étoiles. Un de tes Échos deviendra peut-être un géant... ou un souvenir. Tu joues ?", o: [['Accepter le pacte', 'gamble', -1], ["Refuser poliment", 'none', 1]] },
  { who: 'Dame du carrefour', d: "L'un de tes compagnons rêve d'une autre vie. Laisse-moi le transformer. Je ne sais pas en quoi. Lui non plus.", o: [['Le laisser changer', 'swap', 0], ['Le garder tel quel', 'none', 1]] },
  { who: 'Forgeron des âmes', d: "Donne-moi un peu de la force du plus vaillant. Je la partagerai entre les autres. Ou bien donne-moi de l'or, et personne ne souffre.", o: [['Partager la force', 'share', 1], ["Payer en éclats", 'pay', 0], ['Passer son chemin', 'none', 0]] },
  { who: 'Éteigneur blessé', d: "Mes amis m'ont laissé là. Je connais un secret de Zarkane : il rend les Échos plus forts, mais il laisse une trace. Tu me soignes, ou tu prends le secret ?", o: [['Le soigner sans rien demander', 'kind', 2], ['Exiger le secret', 'dark', -2]] },
];
export const EVENTS = [
  { id: 'xp', name: "Nuit d'étincelles", text: 'Expérience x2 pour tout le monde !', mus: 1 }, { id: 'rare', name: 'Migration rare', text: 'Les Échos rares et épiques sont trois fois plus fréquents !', mus: 1 }, { id: 'money', name: "Pluie d'éclats", text: 'Les combats rapportent deux fois plus d\'éclats !', mus: 1 }, { id: 'lamp', name: 'Lune des liens', text: 'Apprivoiser est bien plus facile !', mus: 1 },
];
export const STATUES = [{ id: 'atk', name: 'Statue du Loup', text: '+20 % de dégâts pendant 15 minutes' }, { id: 'def', name: 'Statue du Bélier', text: '-20 % de dégâts reçus pendant 15 minutes' }, { id: 'luck', name: 'Statue de la Chouette', text: '+35 % de chances d\'apprivoiser et +50 % d\'expérience pendant 15 minutes' }];

// ---------- Échodex : taille, poids et description de chaque espèce ----------
const CORPS = { quad: ['Ses pattes larges ne laissent presque pas de traces.', 'Il gratte le sol trois fois avant de s\'endormir.'], bird: ['Il dort debout, une aile sur les yeux.', 'Il reconnaît un visage vu de très haut, même dix ans après.'], serp: ['Il s\'enroule autour de ce qu\'il veut garder.', 'Il avance sans bruit, mais il déteste être surpris.'], bug: ['Ses antennes vibrent avant la pluie.', 'Il ne se pose jamais deux fois au même endroit.'], fish: ['Il nage dans l\'air comme d\'autres dans l\'eau.', 'Il suit les courants chauds, même en pleine ville.'], golem: ['Il peut rester immobile un hiver entier.', 'Les oiseaux nichent sur ses épaules. Il fait semblant de ne rien voir.'], shroom: ['Il pousse plus qu\'il ne marche.', 'On le croit lent. Il est surtout patient.'], shell: ['Sa coquille garde le bruit du premier jour.', 'Il rentre la tête quand on parle trop fort.'], jelly: ['Son corps laisse passer la lumière, et parfois les secrets.', 'Il flotte à hauteur d\'épaule, par politesse.'], stag: ['Ses bois repoussent plus grands après chaque défaite.', 'Il ne court que s\'il a une bonne raison.'], crab: ['Il marche de côté, mais il sait très bien où il va.', 'Il collectionne les objets ronds.'], wisp: ['On le voit mieux du coin de l\'œil.', 'Il apparaît près des gens qui n\'arrivent pas à dormir.'], drake: ['Il compte ses écailles quand il s\'ennuie.', 'Son souffle change de couleur avec son humeur.'], ray: ['Il glisse sous les bateaux pour en écouter les histoires.', 'Son ombre arrive toujours avant lui.'] };
const NATURE = [['Une braise brûle dans sa poitrine depuis sa naissance.', 'Les nuits froides, on se bat pour dormir à côté de lui.', 'Il déteste la pluie et le dit.'], ['Sa peau reste humide même en plein désert.', 'Il pleure facilement, mais ce n\'est jamais de tristesse.', 'Un seul de ses bonds suffit à remplir un seau.'], ['Des fleurs s\'ouvrent là où il a dormi.', 'Il mange la lumière du matin et boude les jours gris.', 'Les jardiniers le laissent entrer sans frapper.'], ['Ses poils se dressent une minute avant l\'orage.', 'Une lampe s\'allume parfois sur son passage.', 'Il ne tient pas en place, même en rêve.'], ['Il connaît la montagne par le goût de ses cailloux.', 'Sous sa peau, on entend rouler le gravier.', 'Rien ne le presse. Surtout pas toi.'], ['Il sort quand les ombres s\'allongent.', 'Il se nourrit de ce qu\'on a oublié.', 'Son regard met mal à l\'aise, puis on s\'y habitue.'], ['Son souffle dessine des étoiles sur les vitres.', 'La neige ne fond jamais sur son dos.', 'Il fuit le coin du feu, mais pas la compagnie.'], ['Il brille un peu plus les nuits sans lune.', 'On dit qu\'il se souvient d\'un ciel que personne n\'a vu.', 'Il fait un vœu à la place des autres.'], ['Une pièce manque toujours. Il refuse de dire laquelle.', 'Il ronronne comme une machine bien huilée.', 'Il répare les montres sans qu\'on lui demande.']];
export function fiche(id) { const s = SPECIES[id], h = (id * 7919 + 13) % 997, k = [.5, 1, 1.7, 2.6][s.stage], b = { golem: 1.5, quad: 1, bird: .8, bug: .6, wisp: .7, jelly: .8, shell: 1, crab: .8, shroom: .9, stag: 1.3, serp: 1.8, drake: 1.4, fish: 1, ray: 1.3 }[s.body] || 1, t = Math.round(k * b * (8 + h % 5)) / 10, w = { golem: 75, shell: 55, wisp: 3, jelly: 8, bug: 9, bird: 12 }[s.body] || 30; return { num: String(id + 1).padStart(3, '0'), taille: t, poids: Math.max(.3, Math.round(w * t ** 2.2 * (.85 + (h % 30) / 100) * 10) / 10), text: `${NATURE[s.elems[0]][h % 3]} ${CORPS[s.body][h % 2]}${s.elems[1] !== undefined ? ' ' + NATURE[s.elems[1]][(h >> 2) % 3] : ''}` }; }
export const PROF = 'Professeur Ambroise';

// ---------- succès : [id, nom, description, mesure(joueur), objectif, récompense] ----------
const dexN = p => Object.values(p.dex).filter(v => v === 2).length, doneN = p => Object.values(p.q).filter(q => q.s === 'done').length, st_ = (p, k) => p.stat?.[k] || 0, R_ = (money, o) => ({ money, ...o });
export const FEATS = [
  ...[[5, 'Premières lueurs', R_(300)], [25, 'Chasseur d\'Échosphères', R_(1500, { lantern2: 5 })], [60, 'Carnet bien rempli', R_(4000, { lantern3: 3 })], [120, 'Grand naturaliste', R_(12000, { lantern3: 8 })], [200, 'Mémoire vivante', R_(30000, { essence: 40 })], [SPECIES.length, 'Plus un seul blanc', R_(99999, { essence: 99 })]].map(([n, t, r], i) => ({ id: 'dex' + i, t, d: `Apprivoiser ${n} espèces différentes`, f: dexN, n, r })),
  ...[[10, 'Échauffement', R_(300)], [50, 'Habitué des herbes hautes', R_(1500, { potion2: 5 })], [200, 'Infatigable', R_(8000, { essence: 15 })], [500, 'Légende des sentiers', R_(25000, { essence: 40 })]].map(([n, t, r], i) => ({ id: 'win' + i, t, d: `Gagner ${n} combats`, f: p => st_(p, 'win'), n, r })),
  ...[[1, 'Un premier sceau', R_(500)], [5, 'La brume recule', R_(3000, { lantern2: 5 })], [11, 'Gardien du Grand Feu', R_(15000, { lantern3: 5 })], [16, 'Maître des arènes libres', R_(25000, { essence: 30 })], [20, 'Les vingt sceaux', R_(60000, { essence: 60 })], [25, "Tous les sceaux de l'archipel", R_(90000, { essence: 90 })]].map(([n, t, r], i) => ({ id: 'seal' + i, t, d: `Obtenir ${n} sceau${n > 1 ? 'x' : ''} d'arène`, f: p => p.seals.length, n, r })),
  ...[[5, 'Coup de main', R_(800)], [25, 'On parle de toi', R_(5000, { potion3: 3 })], [60, 'Toujours là pour aider', R_(20000, { essence: 25 })], [QUESTS.length, 'Plus personne à aider', R_(60000, { essence: 60 })]].map(([n, t, r], i) => ({ id: 'quest' + i, t, d: `Terminer ${n} quêtes annexes`, f: doneN, n, r })),
  ...[[1, "L'appel du portail", R_(2000, { lantern3: 2 })], [5, 'Chasseur de merveilles', R_(15000, { essence: 20 })], [10, 'Collection impossible', R_(50000, { essence: 50 })], [25, 'Tout au fond de chaque grotte', R_(99999, { essence: 99 })]].map(([n, t, r], i) => ({ id: 'uniq' + i, t, d: `Apprivoiser ${n} Écho${n > 1 ? 's' : ''} unique${n > 1 ? 's' : ''}`, f: p => p.uniq.length, n, r })),
  ...[[1, "Face à l'Ancien", R_(3000, { lantern3: 2 })], [8, "Le cercle s'agrandit", R_(20000, { essence: 25 })], [16, 'Seize autour de la flamme', R_(60000, { essence: 60 })]].map(([n, t, r], i) => ({ id: 'anc' + i, t, d: `Rallier ${n} Ancien${n > 1 ? 's' : ''}`, f: p => p.ancients.length, n, r })),
  ...[[5, 'Premières marches', R_(4000, { essence: 8 })], [15, 'Le vertige', R_(20000, { essence: 25 })], [30, 'Au-dessus des nuages', R_(80000, { essence: 80 })]].map(([n, t, r], i) => ({ id: 'tour' + i, t, d: `Atteindre l'étage ${n} de la Tour des Échos`, f: p => p.tower || 0, n, r })),
  ...[[50, 'Un vrai compagnon', R_(2000)], [100, 'Inséparables', R_(10000, { essence: 15 })], [200, 'Sommet du monde', R_(60000, { essence: 60 })]].map(([n, t, r], i) => ({ id: 'lvl' + i, t, d: `Avoir un Écho de niveau ${n}`, f: p => Math.max(0, ...p.box.map(c => c.lvl)), n, r })),
  ...[[3, 'La main dans les hautes herbes', R_(800)], [20, 'Chercheur de coffres', R_(12000, { lantern3: 4 })], [30, 'Plus un coin inexploré', R_(30000, { essence: 30 })]].map(([n, t, r], i) => ({ id: 'box' + i, t, d: `Ouvrir ${n} coffres`, f: p => p.chests.length, n, r })),
  ...[[1, 'Invité du seigneur', R_(3000, { lantern2: 3 })], [4, 'Quatre couronnes', R_(18000, { essence: 20 })], [8, "Maître de l'archipel", R_(70000, { essence: 60, lantern3: 10 })]].map(([n, t, r], i) => ({ id: 'chateau' + i, t, d: `Vaincre ${n} seigneur${n > 1 ? 's' : ''} de château`, f: p => p.dun.filter(x => x.endsWith('-lord')).length, n, r })),
  { id: 'craft', t: 'Mains habiles', d: "Fabriquer 20 objets à l'atelier", f: p => st_(p, 'craft'), n: 20, r: R_(5000, { essence: 10 }) },
  { id: 'walk', t: 'Semelles usées', d: 'Parcourir 20 000 cases', f: p => st_(p, 'step'), n: 20000, r: R_(10000, { potion3: 5 }) }, { id: 'end1', t: 'Fin du Livre I', d: 'Vaincre Zarkane', f: p => +!!p.ending, n: 1, r: R_(5000) }, { id: 'end2', t: 'Fin du Livre II', d: 'Vaincre Ashkaran', f: p => +!!p.ending2, n: 1, r: R_(30000, { essence: 30 }) },
];
// Atelier : ce qu'on donne, ce qu'on reçoit
export const CRAFT = [{ in: { lantern: 3 }, out: { lantern2: 1 } }, { in: { lantern2: 3 }, out: { lantern3: 1 } }, { in: { potion: 3 }, out: { potion2: 1 } }, { in: { potion2: 3 }, out: { potion3: 1 } }, { in: { essence: 2, potion: 1 }, out: { spark: 1 } }, { in: { spark: 2, lantern2: 1 }, out: { essence: 5 } }, { in: { essence: 6 }, buff: 'atk', name: 'Affûtage', desc: '+20 % de dégâts pendant 15 minutes' }, { in: { essence: 6 }, buff: 'def', name: 'Cuirasse', desc: '-20 % de dégâts reçus pendant 15 minutes' }];
// Tour des Échos : chaque étage est plus dur, jusqu'au niveau 200
export const towerLevel = n => Math.min(200, 60 + n * 5), TOWER_MAX = 60;

// quêtes du camp des fouilleurs
[['Fouilleuse Irma', 'beat', 6, 'Terrain miné', "On a planté douze piquets ce matin. Il en reste un. Les Échos d'ici adorent mâcher le bois. Calme six d'entre eux, et je te garde le dernier piquet en souvenir.", 'Dix piquets debout ! Le onzième, c\'était moi. Je me suis assise dessus.'], ['Croqueur Basile', 'catch', 4, 'Portraits de famille', "Soixante-six millions d'années sans un seul portrait correct. Capture quatre Échos du Val, que je les dessine de près. De loin, ils bougent.", "Regarde ce sourire ! Enfin, ces dents. C'est pareil, non ?"], ['Vieux Ferdinand', 'beat', 10, 'La nuit des pas', "Ça fait boum, la nuit. Boum, boum, boum. Et le matin, mes bottes ne sont plus à la même place. Dix combats, et ils apprendront le silence.", "J'ai dormi comme une pierre. Une pierre heureuse."]].forEach(([who, kind, n, title, text, thanks], i) => QUESTS.push({ id: `${VAL}s${i}`, r: VAL, i, who, kind, n, title, text, thanks, reward: { money: 2600 + i * 700, lantern3: 2, essence: 6 + i * 2 } }));
