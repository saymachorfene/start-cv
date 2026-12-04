# Start — dossier d'hébergement sécurisé

Contenu : `index.html` (le site, un seul fichier, aucune dépendance externe), `_headers` (en-têtes de sécurité Netlify / Cloudflare Pages), `vercel.json` (mêmes en-têtes pour Vercel), `rehash.py` (outil de maintenance).

## Mettre en ligne
- **Netlify ou Cloudflare Pages** : glissez-déposez le dossier. Les en-têtes de `_headers` sont appliqués automatiquement.
- **Vercel** : importez le dossier, `vercel.json` applique les en-têtes.
- **GitHub Pages** : possible, mais GitHub ne permet pas de définir des en-têtes HTTP. Le site garde alors la CSP intégrée dans la page (balise `meta`), mais pas `frame-ancestors`, `X-Frame-Options` ni HSTS automatique. Un script du site masque son contenu s'il est affiché dans un cadre (protection partielle contre le clickjacking). Pour la protection complète, préférez un des hébergeurs ci-dessus.
- Utilisez **HTTPS uniquement** (activé par défaut chez ces hébergeurs).

## Ce qui a été fait
1. **Aucun service tiers au chargement** : la bibliothèque PDF (jsPDF 4.2.1, licence MIT, sans vulnérabilité connue à la vérification) est incluse dans la page. Plus de CDN, donc plus de risque de script modifié en route. Le site n'envoie aucune donnée à un serveur : pas de `fetch`, pas d'analytique, pas de cookies.
2. **CSP stricte** : seuls les 2 scripts du site (empreintes SHA-256) peuvent s'exécuter ; connexions réseau, cadres, formulaires, objets et polices externes sont interdits.
3. **Protection XSS** : tout texte saisi est échappé avant affichage (`& < > " '`), les liens ne sont créés que pour des adresses `https://`, `mailto:` ou `tel:` valides, et la photo / la signature ne sont affichées que si ce sont de vraies images en base64.
4. **Fichiers importés** : type (PNG, JPEG, WebP), taille (5 Mo) et dimensions contrôlés, puis ré-encodés par le navigateur.
5. **Stockage** : lecture JSON protégée contre la pollution de prototype.
6. **Comptes locaux** : mot de passe de 8 à 128 caractères, dérivation PBKDF2-SHA-256 (600 000 itérations, sel aléatoire cryptographique), comparaison à temps constant, verrouillage progressif après 5 échecs, bouton « Supprimer mon compte et mes données ».
7. En-têtes : `nosniff`, `X-Frame-Options`, `Referrer-Policy: no-referrer`, `Permissions-Policy`, COOP/CORP, HSTS.

## Limites à connaître (à dire honnêtement dans le rapport)
- Les « comptes » sont **locaux au navigateur** : les données restent sur l'appareil et ne sont **pas chiffrées**. Quelqu'un qui utilise le même navigateur peut les lire. Pour de vrais comptes (connexion depuis plusieurs appareils), il faut un serveur et une base de données.
- Le site ne contient pas de moteur d'IA externe : l'« IA » est faite de règles locales.
- Une CSP/HTTPS ne remplace pas la mise à jour : surveillez les avis de sécurité de jsPDF.

## Si vous modifiez le code
Toute modification du JavaScript change son empreinte et le navigateur **bloquera le script**. Lancez ensuite : `python3 rehash.py` (dans ce dossier), puis redéployez.
