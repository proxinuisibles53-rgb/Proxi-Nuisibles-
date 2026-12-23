import { lireClics } from "../../src/clics.mjs";

export function onRequestGet({ request, env }) {
  return lireClics(request, env);
}
