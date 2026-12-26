-- Grupos de clientes no WhatsApp: só o servidor (service role) lê e grava; RLS ligado sem políticas.
create table public.wpp_config (
  id boolean primary key default true check (id),
  token_hash text not null,               -- SHA-256 do token que fica na VPS
  atualizado_em timestamptz not null default now()
);
create table public.wpp_grupos (
  id text primary key,
  nome text,
  pessoas int,
  ativo boolean not null default false,    -- só grupo liberado tem mensagem guardada
  cliente text,
  visto_em timestamptz not null default now()
);
create table public.wpp_mensagens (
  id text not null,
  grupo_id text not null references public.wpp_grupos(id) on delete cascade,
  autor text,
  autor_nome text,
  do_time boolean not null default false,
  tipo text not null,
  texto text,
  arquivo text,                            -- caminho no bucket privado wpp-arquivos
  arquivo_nome text,
  mime text,
  arquivo_grande boolean not null default false,
  responde_a text,
  situacao text not null default 'nova' check (situacao in ('nova','triada','resolvida','ignorada')),
  enviada_em timestamptz not null,
  recebida_em timestamptz not null default now(),
  primary key (grupo_id, id)
);
create index wpp_mensagens_fila on public.wpp_mensagens (situacao, enviada_em);
alter table public.wpp_config enable row level security;
alter table public.wpp_grupos enable row level security;
alter table public.wpp_mensagens enable row level security;
revoke all on public.wpp_config, public.wpp_grupos, public.wpp_mensagens from anon, authenticated;
insert into storage.buckets (id, name, public, file_size_limit) values ('wpp-arquivos', 'wpp-arquivos', false, 20971520) on conflict (id) do nothing;

-- Chave de leitura: vale para um arquivo, uma vez, por pouco tempo. Só o SHA-256 fica no banco.
create table public.wpp_leituras (
  token_hash text primary key,
  arquivo text not null,
  expira_em timestamptz not null default now() + interval '15 minutes'
);
alter table public.wpp_leituras enable row level security;
revoke all on public.wpp_leituras from anon, authenticated;
alter table public.wpp_mensagens add column conteudo text; -- transcrição do áudio ou resumo do arquivo

-- Avisos para a pessoa responsável, enviados pela VPS ao número fixado nela (nexa-wpp avisar)
create table public.wpp_avisos (
  id bigint generated always as identity primary key,
  texto text not null check (length(texto) between 1 and 3000),
  situacao text not null default 'pendente' check (situacao in ('pendente','enviando','enviado','falhou')),
  tentativas int not null default 0,
  criado_em timestamptz not null default now(),
  atualizado_em timestamptz not null default now()
);
alter table public.wpp_avisos enable row level security;
revoke all on public.wpp_avisos from anon, authenticated;

-- Resposta sugerida que a pessoa responsável aprova pelo WhatsApp pessoal (OK <id>)
alter table public.wpp_avisos
  add column grupo_id text references public.wpp_grupos(id) on delete cascade,
  add column resposta text check (length(resposta) between 1 and 2000),
  add column resposta_situacao text check (resposta_situacao in ('aguardando','aprovada','enviada','falhou','cancelada')),
  add column resposta_final text,
  add column respondida_em timestamptz,
  add constraint wpp_avisos_resposta_grupo check (resposta is null or grupo_id is not null);

-- Base do projeto do cliente, consultada antes de sugerir respostas (o conteúdo fica só no banco)
alter table public.wpp_grupos add column contexto text, add column contexto_em timestamptz;
