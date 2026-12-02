-- ========================================================
-- MIGRACIÓN 004: MEJORAS DE MENSAJES DE CONTACTO Y BANDEJA ADMIN
-- Proyecto: RefugiPet
-- Objetivo: Agregar asunto, archivado, fecha de lectura y registro
--           de respuesta del administrador en la tabla contactos.
-- Compatibilidad: Columnas NULLABLE o con DEFAULT seguro,
--                 100% no destructiva con registros existentes.
-- ========================================================

ALTER TABLE contactos
ADD COLUMN IF NOT EXISTS asunto VARCHAR(200),
ADD COLUMN IF NOT EXISTS archivado BOOLEAN NOT NULL DEFAULT FALSE,
ADD COLUMN IF NOT EXISTS leido_en TIMESTAMP WITH TIME ZONE,
ADD COLUMN IF NOT EXISTS respuesta_admin TEXT,
ADD COLUMN IF NOT EXISTS respondido_en TIMESTAMP WITH TIME ZONE,
ADD COLUMN IF NOT EXISTS respondido_por INTEGER REFERENCES usuarios(id) ON DELETE SET NULL;

CREATE INDEX IF NOT EXISTS ix_contactos_estado ON contactos(estado);
CREATE INDEX IF NOT EXISTS ix_contactos_archivado ON contactos(archivado);
