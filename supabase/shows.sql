-- Proyecto Supabase: producciones-entretenimiento (airprepghhudokzlbmfy)
-- Una fila por show. Sin usuarios: cualquiera con el enlace del sitio puede leer y editar.
-- No se puede borrar desde el sitio. Cada 10 minutos de edición se guarda una copia
-- de la versión anterior en privado.shows_historial (60 días), solo visible desde el panel de Supabase.
create table public.shows (
  id text primary key check (id in ('ilusion','la-mezcla-perfecta','enfiesta2')),
  data jsonb not null check (jsonb_typeof(data) = 'object' and pg_column_size(data) < 4000000),
  version bigint not null default 1,
  updated_at timestamptz not null default now()
);
alter table public.shows enable row level security;
revoke all on public.shows from anon, authenticated;
grant select, insert, update on public.shows to anon, authenticated;
create policy "leer shows" on public.shows for select to anon, authenticated using (true);
create policy "crear shows" on public.shows for insert to anon, authenticated with check (true);
create policy "editar shows" on public.shows for update to anon, authenticated using (true) with check (true);
-- Historial y disparador: ver la migración shows_compartidos en el panel de Supabase.
-- Para agregar un show nuevo: ampliar el check de id y sumarlo a SHOWS en construir.py.
-- Restaurar una versión: update public.shows set data = (select data from privado.shows_historial where n = <n>) where id = '<show>';
-- 10 dic 2026: La Mezcla Perfecta pasó a llamarse EnFiesta2 (fila 'enfiesta2'). La fila 'la-mezcla-perfecta' queda como archivo de la escaleta v2.
-- 19 dic 2026: archivo de revisiones emitidas (solo lectura desde el sitio).
-- public.shows_revisiones guarda el show tal como quedó cada revisión del guion al emitirse la siguiente.
-- Lo llena el disparador archivar_revision (cuando cambia data->rev->actual); no tiene permisos de edición ni de borrado.
-- Las revisiones Blanco a Verde de EnFiesta2 se cargaron desde privado.shows_historial (filas 26, 30, 33, 41 y 55).
