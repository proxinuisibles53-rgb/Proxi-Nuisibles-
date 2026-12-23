/* Worker Proxi Nuisibles
   - sert le site statique (dossier public/) : comportement inchange
   - expose /api/avis : note et nombre d'avis lus sur la fiche Google
   Voir src/avis.js pour la logique et les variables attendues. */

import { servirAvis } from "./avis.mjs";
import { noterClic, lireClics } from "./clics.mjs";
export { Compteur } from "./clics.mjs";

export default {
  async fetch(request, env, ctx) {
    if (new URL(request.url).pathname === "/api/avis") {
      return servirAvis(request, env, ctx);
    }
    if (new URL(request.url).pathname === "/api/clic") {
      return noterClic(request, env);
    }
    if (new URL(request.url).pathname === "/api/clics") {
      return lireClics(request, env);
    }
    if (env.ASSETS) {
      return env.ASSETS.fetch(request);
    }
    return new Response("Not found", { status: 404 });
  },
};
