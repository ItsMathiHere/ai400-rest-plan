/**
 * Route table for the three blueprint screens (§7).
 *
 *   /                      Squad overview
 *   /players/:playerId     Player detail
 *   /players/:playerId/decision  Session decision
 *   /import                Dataset import + validation report
 *
 * Stitch screens ship with `href="#"` placeholders — every one of them must be
 * replaced with a react-router <Link> pointing at a real route, including the
 * app title in the top bar.
 *
 * TODO: define the route objects.
 */
