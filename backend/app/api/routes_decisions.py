"""PUT /api/decisions/{player_id} — save the coach's final session option (§6).

Decisions are stored in their own table so the coach's final call is never
confused with the system suggestion (§5, §9).

TODO: implement the route, plus a GET for decision history.
"""
