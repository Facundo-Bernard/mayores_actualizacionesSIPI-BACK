"""Catálogo inicial de acciones de Shooter Turn."""

COLLECTION = "shooter_turn_actions"

ACTIONS = [
    {"_id": "A01", "tipo": "ATTACK", "nombre": "Atacar", "parametros": ["balas", "multiplicador"], "descripcion": "Ejecutar un ataque."},
    {"_id": "A02", "tipo": "BLOCK", "nombre": "Bloquear", "parametros": ["porcentaje"], "descripcion": "Anular o bloquear daño."},
    {"_id": "A03", "tipo": "MODIFY_STAT", "nombre": "Modificar estadística", "parametros": ["atributo", "operacion", "valor"], "descripcion": "Modificar una estadística de una entidad."},
    {"_id": "A04", "tipo": "MODIFY_ATTACK", "nombre": "Modificar ataque", "parametros": ["atributo", "operacion", "valor"], "descripcion": "Modificar una propiedad de un ataque."},
    {"_id": "A05", "tipo": "RELOAD", "nombre": "Recargar", "parametros": ["arma"], "descripcion": "Restaurar la munición."},
    {"_id": "A06", "tipo": "SWITCH_WEAPON", "nombre": "Cambiar arma", "parametros": ["arma"], "descripcion": "Cambiar el arma equipada."},
    {"_id": "A07", "tipo": "HEAL", "nombre": "Curar", "parametros": ["cantidad", "modalidad"], "descripcion": "Recuperar HP."},
    {"_id": "A08", "tipo": "DRAW_OR_SEARCH", "nombre": "Obtener o intercambiar cartas", "parametros": ["filtro", "cantidad", "modalidad"], "descripcion": "Obtener o intercambiar cartas del mazo."},
]


async def seed_actions(db):
    """Inserta las definiciones faltantes sin sobrescribir datos existentes."""
    for action in ACTIONS:
        await db[COLLECTION].update_one(
            {"_id": action["_id"]}, {"$setOnInsert": action}, upsert=True
        )
