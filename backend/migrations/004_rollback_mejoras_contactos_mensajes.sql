-- ========================================================
-- ROLLBACK 004: MEJORAS DE MENSAJES DE CONTACTO
-- Proyecto: RefugiPet
-- ========================================================

DROP INDEX IF EXISTS ix_contactos_archivado;
DROP INDEX IF EXISTS ix_contactos_estado;

ALTER TABLE contactos
DROP COLUMN IF EXISTS respondido_por,
DROP COLUMN IF EXISTS respondido_en,
DROP COLUMN IF EXISTS respuesta_admin,
DROP COLUMN IF EXISTS leido_en,
DROP COLUMN IF EXISTS archivado,
DROP COLUMN IF EXISTS asunto;
