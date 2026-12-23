/* Compteur d'appels a l'action : telephone, WhatsApp, e-mail, formulaire.
   Seuls des totaux par jour et par page sont gardes : ni adresse IP, ni
   cookie, ni identifiant de visiteur.
   - POST /api/clic   {t: type, p: page}  : +1
   - GET  /api/clics  (en-tete x-cle)     : totaux, reserves a Gwendal
   La cle n'est pas dans le depot : seule son empreinte SHA-256 y figure. */
import { DurableObject } from "cloudflare:workers";

const TYPES = ["appel", "whatsapp", "email", "formulaire"];
const EMPREINTE = "5455c1c5d349570541d53589c7a25ff234c81d8345bae4774670d20967761609";

export class Compteur extends DurableObject {
  constructor(ctx, env) {
    super(ctx, env);
    ctx.storage.sql.exec("CREATE TABLE IF NOT EXISTS clics (jour TEXT, type TEXT, page TEXT, n INTEGER, PRIMARY KEY (jour, type, page))");
  }
  ajouter(jour, type, page) {
    this.ctx.storage.sql.exec("INSERT INTO clics VALUES (?,?,?,1) ON CONFLICT DO UPDATE SET n = n + 1", jour, type, page);
  }
  lire() {
    return this.ctx.storage.sql.exec("SELECT jour, type, page, n FROM clics WHERE jour >= date('now','-400 days') ORDER BY jour DESC").toArray();
  }
}

const rep = (o, s = 200) => new Response(JSON.stringify(o), { status: s, headers: { "content-type": "application/json; charset=utf-8", "cache-control": "no-store", "x-robots-tag": "noindex" } });
const compteur = (env) => env.COMPTEUR.get(env.COMPTEUR.idFromName("site"));

export async function noterClic(request, env) {
  if (request.method !== "POST") return rep({ ok: false }, 405);
  if (request.headers.get("origin") !== new URL(request.url).origin) return rep({ ok: false }, 403);
  let d;
  try { d = JSON.parse((await request.text()).slice(0, 500)); } catch { return rep({ ok: false }, 400); }
  const page = String((d && d.p) || "");
  if (!d || !TYPES.includes(d.t) || !/^\/[a-z0-9\-\/]{0,120}$/.test(page)) return rep({ ok: false }, 400);
  /* La page doit exister : evite de remplir la table d'adresses inventees. */
  const existe = await env.ASSETS.fetch(new Request(new URL(page, request.url), { method: "HEAD" }));
  if (!existe.ok) return rep({ ok: false }, 400);
  const jour = new Intl.DateTimeFormat("sv-SE", { timeZone: "Europe/Paris" }).format(new Date());
  await compteur(env).ajouter(jour, d.t, page);
  return new Response(null, { status: 204 });
}

export async function lireClics(request, env) {
  const cle = request.headers.get("x-cle") || "";
  const h = await crypto.subtle.digest("SHA-256", new TextEncoder().encode(cle));
  const hex = [...new Uint8Array(h)].map((x) => x.toString(16).padStart(2, "0")).join("");
  if (hex !== EMPREINTE) return rep({ ok: false }, 403);
  return rep({ ok: true, clics: await compteur(env).lire() });
}
