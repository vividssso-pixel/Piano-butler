// Piano Butler shop v1 (Stripe TEST MODE), Studio room 21 Dec 2026. Logic and comments: ../_shared/shop.ts.
import { handleCreateCheckout, denoDeps } from '../_shared/shop.ts';
const deps = denoDeps((k) => Deno.env.get(k));
Deno.serve((req) => handleCreateCheckout(req, deps));
