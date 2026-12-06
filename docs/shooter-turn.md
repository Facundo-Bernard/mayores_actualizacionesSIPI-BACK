# Shooter Turn

## Alcance inicial

Shooter Turn tiene un espacio propio en el backend: `app/features/shooter_turn/` y la colección MongoDB `shooter_turn_actions`. Comparte la base de datos configurada por la aplicación, pero no las colecciones ni las acciones de King’s Court.

Esta primera etapa incorpora **solo el catálogo de ocho tipos de acción**. Las definiciones se insertan al iniciar el backend si no existen; los registros existentes no se sobrescriben. El administrador puede consultarlas con `GET /api/shooter-turn/admin/acciones`, usando el Bearer token de administrador. Esta ruta devuelve definiciones, no ejecuta acciones. La interfaz del panel todavía no consume este catálogo.

## Acciones

| ID | Tipo | Parámetros | Responsabilidad |
| --- | --- | --- | --- |
| A01 | `ATTACK` | `balas`, `multiplicador` | Ejecutar un ataque. |
| A02 | `BLOCK` | `porcentaje` | Anular o bloquear daño. |
| A03 | `MODIFY_STAT` | `atributo`, `operacion`, `valor` | Modificar estadísticas de una entidad. |
| A04 | `MODIFY_ATTACK` | `atributo`, `operacion`, `valor` | Modificar propiedades de un ataque. |
| A05 | `RELOAD` | `arma` | Restaurar munición. |
| A06 | `SWITCH_WEAPON` | `arma` | Cambiar el arma equipada. |
| A07 | `HEAL` | `cantidad`, `modalidad` | Recuperar HP. |
| A08 | `DRAW_OR_SEARCH` | `filtro`, `cantidad`, `modalidad` | Obtener o intercambiar cartas del mazo. |

Las operaciones de modificación propuestas son `ADD`, `SUBTRACT`, `MULTIPLY` y `SET`. Los nombres de parámetros describen el catálogo; aún no validan valores ni ejecutan reglas. La unidad de porcentaje, las modalidades y demás detalles quedan por definir antes de implementar el combate.

Una futura carta podrá contener varios bloques de acciones ordenados, cada uno con su tipo y parámetros. La ejecución secuencial es una regla propuesta para esa etapa, no una funcionalidad implementada ahora.

## Fuera de esta etapa

Cartas, checks, duraciones, efectos, armas, jugadores, gestor de combate y máquina de estados. No se crearon datos de partida ni se incorporaron las 23 cartas del documento de diseño. Las reglas de munición, daño, bloqueo y curación siguen siendo propuestas a validar cuando se implemente el motor.
