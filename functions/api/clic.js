import { noterClic } from "../../src/clics.mjs";

export function onRequestPost({ request, env }) {
  return noterClic(request, env);
}
