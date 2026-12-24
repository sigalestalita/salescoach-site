#!/usr/bin/env bash
# NEXA · leitor dos grupos de clientes no WhatsApp (Evolution API, só leitura)
# Rodar na VPS, como root:  bash instalar.sh     (pode rodar de novo: mantém as chaves e a conexão)
set -euo pipefail
DESTINO="${NEXA_DESTINO:-https://atzwinvlemkyttkrdumn.supabase.co/functions/v1/wpp-grupos}"
DIR=/opt/nexa-wpp
[ "$(id -u)" = 0 ] || { echo "Rode como root: sudo bash instalar.sh"; exit 1; }
echo "1/4 Preparando o servidor"
falta=""; for c in curl jq qrencode openssl; do command -v $c >/dev/null || falta="$falta $c"; done
[ -z "$falta" ] || { apt-get update -qq; DEBIAN_FRONTEND=noninteractive apt-get install -y -qq $falta >/dev/null; }
command -v docker >/dev/null || curl -fsSL https://get.docker.com | sh >/dev/null
docker compose version >/dev/null
mkdir -p "$DIR"; chmod 700 "$DIR"; cd "$DIR"; umask 077
echo "2/4 Criando chaves (ficam só neste servidor)"
if [ ! -f .env ]; then
  cat > .env <<E
CHAVE_API=$(openssl rand -hex 24)
SENHA_BANCO=$(openssl rand -hex 24)
TOKEN_ENVIO=$(openssl rand -hex 32)
E
fi
sed -i '/^DESTINO=/d' .env; echo "DESTINO=$DESTINO" >> .env
cat > filtro.js <<'E'
// Recebe os avisos da Evolution dentro do servidor e só deixa sair mensagem de GRUPO.
// Conversa particular é descartada aqui, sem gravar nem registrar nada.
const http = require('http');
const { DESTINO, TOKEN_ENVIO, CHAVE_API, AVISO_NUMERO = '', EVOLUTION = 'http://api:8080' } = process.env;
const LIMITE = 15 * 1024 * 1024; // arquivo maior que isso segue só como aviso, sem o conteúdo
const cont = { grupo: 0, descartadas: 0, falhas: 0, ultimo: null, avisos: 0 };
const TIPOS = { conversation: 'texto', extendedTextMessage: 'texto', imageMessage: 'imagem', videoMessage: 'video', ptvMessage: 'video', audioMessage: 'audio',
  documentMessage: 'documento', stickerMessage: 'figurinha', locationMessage: 'local', contactMessage: 'contato', contactsArrayMessage: 'contato', pollCreationMessageV3: 'enquete', pollCreationMessage: 'enquete' };
function abre(m = {}) { for (const k of ['ephemeralMessage', 'viewOnceMessage', 'viewOnceMessageV2', 'documentWithCaptionMessage', 'editedMessage']) if (m[k]?.message) return { base64: m.base64, ...abre(m[k].message) }; return m; }
function monta(d) {
  const m = abre(d.message), k = Object.keys(TIPOS).find((t) => m[t]); if (!k) return null;
  const c = typeof m[k] === 'string' ? { text: m[k] } : m[k], ctx = c.contextInfo || d.contextInfo || {};
  const b64 = d.message?.base64 || m.base64 || null, grande = !!b64 && b64.length * 0.75 > LIMITE;
  return { id: d.key.id, grupo: d.key.remoteJid, autor: d.key.participantAlt || d.key.participant || null, autor_nome: d.pushName || null, do_time: !!d.key.fromMe,
    tipo: TIPOS[k], texto: c.text || c.caption || c.name || c.displayName || null, mime: c.mimetype || null, arquivo_nome: c.fileName || null,
    responde_a: ctx.stanzaId || null, enviada_em: Number(d.messageTimestamp?.low ?? d.messageTimestamp) || null, arquivo_grande: grande, base64: grande ? null : b64 };
}
const envia = (corpo) => fetch(DESTINO, { method: 'POST', headers: { 'content-type': 'application/json', 'x-nexa-token': TOKEN_ENVIO }, body: JSON.stringify(corpo), signal: AbortSignal.timeout(50000) });
// O que este número envia: avisos para AVISO_NUMERO (definido aqui na VPS, com: nexa-wpp avisar <numero>)
// e, no grupo, só a resposta que AVISO_NUMERO aprovar respondendo ao aviso (OK, TROCA ou NÃO).
const LIM = { aviso: 10, conversa: 20, grupo: 20 }, horas = { aviso: [], conversa: [], grupo: [] };
async function manda(texto, tipo = 'aviso', para = AVISO_NUMERO) {
  horas[tipo] = horas[tipo].filter((h) => h > Date.now() - 3600e3); if (horas[tipo].length >= LIM[tipo]) throw new Error('limite por hora');
  const r = await fetch(`${EVOLUTION}/message/sendText/nexa`, { method: 'POST', headers: { 'content-type': 'application/json', apikey: CHAVE_API }, body: JSON.stringify({ number: para, text: String(texto).slice(0, 3000) }), signal: AbortSignal.timeout(40000) });
  const t = await r.text(); if (!r.ok) throw new Error('evolution ' + r.status); horas[tipo].push(Date.now()); if (tipo === 'aviso') cont.avisos++;
  try { return JSON.parse(t).key?.id || null; } catch { return null; }
}
// 55 + DDD + 8 últimos dígitos: o WhatsApp às vezes guarda o número sem o 9
const curto = (n) => { const d = String(n).split('@')[0].split(':')[0].replace(/\D/g, ''); return d.length >= 12 ? d.slice(0, 4) + d.slice(-8) : ''; };
const doResponsavel = (k) => !k.fromMe && /^\d{12,13}$/.test(AVISO_NUMERO) && [k.remoteJid, k.remoteJidAlt].some((j) => String(j || '').endsWith('@s.whatsapp.net') && curto(j) === curto(AVISO_NUMERO));
function comando(txt) {
  const x = String(txt || '').trim(); let m;
  if ((m = /^(?:ok|okay|sim|pode mandar|manda|pode enviar|envia|👍)\s*#?(\d{1,9})?\s*[.!]*$/iu.exec(x))) return { tipo: 'ok', codigo: m[1] ? +m[1] : null };
  if ((m = /^(?:n[ãa]o|cancela|cancelar)\s*#?(\d{1,9})?\s*[.!]*$/iu.exec(x))) return { tipo: 'nao', codigo: m[1] ? +m[1] : null };
  if ((m = /^(?:troca|trocar|muda|mudar)\s*#?(\d{1,9})?\s*[:\-]\s*([\s\S]+)$/iu.exec(x))) return { tipo: 'troca', codigo: m[1] ? +m[1] : null, texto: m[2].trim() };
  return null;
}
const vistos = new Set();
async function aprovacao(d) {
  const m = abre(d.message), c = comando(m.conversation || m.extendedTextMessage?.text);
  if (!c || vistos.has(d.key.id) || Date.now() / 1000 - Number(d.messageTimestamp?.low ?? d.messageTimestamp) > 3600) return;
  vistos.add(d.key.id); if (vistos.size > 500) vistos.delete(vistos.values().next().value);
  const s = await envia({ acao: 'comando', ...c }); if (!s.ok) return manda('Tive um problema aqui e não mandei nada no grupo. Tenta de novo daqui a pouco.', 'conversa');
  const j = await s.json(); if (j.dizer) return manda(j.dizer, 'conversa'); if (!j.grupo?.endsWith('@g.us') || !j.texto) return;
  let ok = true, id = null; try { id = await manda(j.texto, 'grupo', j.grupo); } catch (e) { ok = false; console.log('resposta não enviada:', e.message); }
  await envia({ acao: 'comando_resultado', id: j.id, ok, msg: id }).catch(() => {});
  await manda(ok ? `Enviado no grupo ${j.nome || ''} ✅` : 'Não consegui mandar no grupo. Confere lá antes de tentar de novo, por favor.', 'conversa');
}
async function avisos() {
  try {
    const s = await envia({ acao: 'avisos' }); if (!s.ok) return;
    for (const a of (await s.json()).avisos || []) {
      let ok = true; try { await manda(a.texto); } catch (e) { ok = false; console.log('aviso não enviado:', e.message); }
      await envia({ acao: 'aviso_resultado', id: a.id, ok });
    }
  } catch (e) { console.log('avisos:', e.name); }
}
if (/^\d{12,13}$/.test(AVISO_NUMERO)) (async () => { for (;;) { await avisos(); await new Promise((k) => setTimeout(k, Number(process.env.INTERVALO) || 60000)); } })();
http.createServer((q, r) => {
  const fim = (s, o = {}) => { r.writeHead(s, { 'content-type': 'application/json' }); r.end(JSON.stringify(o)); };
  if (q.method === 'GET') return fim(200, cont);
  const p = []; q.on('data', (x) => p.push(x)); q.on('error', () => fim(400)); q.on('end', async () => {
    let j; try { j = JSON.parse(Buffer.concat(p).toString()); } catch { return fim(400); }
    try {
      let corpo;
      if (q.url === '/grupos') corpo = { acao: 'grupos', grupos: j.map((g) => ({ id: g.id, nome: g.subject, pessoas: g.size })) };
      else {
        const d = j.data, grupo = j.event === 'messages.upsert' && d?.key?.remoteJid?.endsWith('@g.us'), msg = grupo && monta(d);
        if (!msg) {
          if (j.event === 'messages.upsert' && d?.key && doResponsavel(d.key)) { fim(200); return aprovacao(d).catch((e) => console.log('aprovação:', e.message)); }
          cont.descartadas++; return fim(200);
        }
        corpo = { acao: 'mensagem', mensagem: msg };
      }
      const s = await envia(corpo), t = await s.text();
      if (s.ok) { if (corpo.acao === 'mensagem') { cont.grupo++; cont.ultimo = new Date().toISOString(); } return fim(200, { ok: true }); }
      cont.falhas++; if (q.url === '/grupos') return fim(502, { erro: s.status, detalhe: t.slice(0, 200) }); fim(s.status === 401 ? 401 : 503);
    } catch (e) { cont.falhas++; fim(503, { erro: e.name }); }
  });
}).listen(3000);
E
cat > docker-compose.yml <<'E'
name: nexa-wpp
services:
  api:
    image: evoapicloud/evolution-api:v2.3.8
    restart: always
    depends_on: { banco: { condition: service_healthy }, filtro: { condition: service_started } }
    ports: ["127.0.0.1:18080:8080"]   # só acessível de dentro do servidor
    volumes: [instancias:/evolution/instances]
    logging: { driver: none }          # a Evolution imprime todas as mensagens: nada fica registrado
    environment:
      SERVER_URL: http://localhost:8080
      TELEMETRY_ENABLED: "false"
      LOG_LEVEL: ERROR
      DEL_INSTANCE: "false"
      DATABASE_PROVIDER: postgresql
      DATABASE_CONNECTION_URI: postgresql://evolution:${SENHA_BANCO}@banco:5432/evolution?schema=evolution_api
      DATABASE_CONNECTION_CLIENT_NAME: nexa
      DATABASE_SAVE_DATA_INSTANCE: "true"
      DATABASE_SAVE_DATA_NEW_MESSAGE: "false"
      DATABASE_SAVE_MESSAGE_UPDATE: "false"
      DATABASE_SAVE_DATA_CONTACTS: "false"
      DATABASE_SAVE_DATA_CHATS: "false"
      DATABASE_SAVE_DATA_LABELS: "false"
      DATABASE_SAVE_DATA_HISTORIC: "false"
      DATABASE_SAVE_IS_ON_WHATSAPP: "false"
      CACHE_REDIS_ENABLED: "false"
      CACHE_LOCAL_ENABLED: "true"
      CONFIG_SESSION_PHONE_CLIENT: NEXA grupos
      CONFIG_SESSION_PHONE_NAME: Chrome
      AUTHENTICATION_API_KEY: ${CHAVE_API}
      AUTHENTICATION_EXPOSE_IN_FETCH_INSTANCES: "false"
  filtro:
    image: node:22-alpine
    restart: always
    user: node
    command: node /app/filtro.js
    volumes: ["./filtro.js:/app/filtro.js:ro"]
    environment: { DESTINO: "${DESTINO}", TOKEN_ENVIO: "${TOKEN_ENVIO}", CHAVE_API: "${CHAVE_API}", AVISO_NUMERO: "${AVISO_NUMERO:-}" }
    ports: ["127.0.0.1:18081:3000"]
    logging: { driver: json-file, options: { max-size: 1m, max-file: "2" } }
  banco:
    image: postgres:15-alpine
    restart: always
    environment: { POSTGRES_DB: evolution, POSTGRES_USER: evolution, POSTGRES_PASSWORD: "${SENHA_BANCO}" }
    volumes: [banco:/var/lib/postgresql/data]
    healthcheck: { test: ["CMD-SHELL", "pg_isready -U evolution"], interval: 5s, timeout: 3s, retries: 20 }
    logging: { driver: json-file, options: { max-size: 1m, max-file: "2" } }
volumes: { instancias: {}, banco: {} }
E
chmod 644 filtro.js
cat > /usr/local/bin/nexa-wpp <<'E'
#!/usr/bin/env bash
set -euo pipefail
cd /opt/nexa-wpp; . ./.env; A=http://127.0.0.1:18080; F=http://127.0.0.1:18081; N=nexa
api() { curl -sS -m 60 -H "apikey: $CHAVE_API" -H 'content-type: application/json' "$@"; }
estado() { api "$A/instance/connectionState/$N" | jq -r '.instance.state // "sem conexão"' 2>/dev/null || echo "fora do ar"; }
case "${1:-ajuda}" in
  conectar)
    [ "$(estado)" = open ] && { echo "Já está conectado."; exit 0; }
    if [ "$(api "$A/instance/fetchInstances" | jq "[.[]?|select(.name==\"$N\")]|length")" = 0 ]; then
      jq -n --arg n $N '{instanceName:$n,integration:"WHATSAPP-BAILEYS",qrcode:false,rejectCall:false,groupsIgnore:false,alwaysOnline:false,readMessages:false,readStatus:false,syncFullHistory:false,
        webhook:{enabled:true,url:"http://filtro:3000/",byEvents:false,base64:true,events:["MESSAGES_UPSERT"]}}' | api -X POST "$A/instance/create" -d @- | jq -e '.instance.instanceName' >/dev/null || { echo "Não consegui criar a conexão."; exit 1; }
    fi
    echo "No celular: WhatsApp Business > Aparelhos conectados > Conectar aparelho"
    for i in $(seq 1 8); do
      c=$(api "$A/instance/connect/$N" | jq -r '.code // empty'); [ -n "$c" ] && { echo; qrencode -t ANSIUTF8 -m 2 "$c"; echo "Código $i de 8 (troca sozinho a cada 20 segundos)"; }
      for s in $(seq 1 10); do sleep 2; [ "$(estado)" = open ] && { echo; echo "Conectado. Agora rode: nexa-wpp grupos"; exit 0; }; done
    done; echo "O tempo acabou. Rode de novo: nexa-wpp conectar";;
  grupos)
    [ "$(estado)" = open ] || { echo "Ainda não está conectado."; exit 1; }
    api -m 180 "$A/group/fetchAllGroups/$N?getParticipants=false" > /tmp/.g; jq -e 'type=="array"' /tmp/.g >/dev/null || { rm -f /tmp/.g; echo "O WhatsApp não devolveu os grupos. Tente de novo em alguns minutos."; exit 1; }
    jq -r '.[]|"- \(.subject) (\(.size) pessoas)"' /tmp/.g; curl -sS -m 60 -H 'content-type: application/json' "$F/grupos" -d @/tmp/.g | jq -r 'if .ok then "Lista enviada para a NEXA." else "Não consegui enviar a lista (erro \(.erro))." end'; rm -f /tmp/.g;;
  status) echo "WhatsApp: $(estado)"; curl -sS -m 5 "$F" | jq -r '"Mensagens de grupo enviadas: \(.grupo)\nDescartadas aqui (particulares e avisos): \(.descartadas)\nFalhas de envio: \(.falhas)\nÚltima: \(.ultimo // "nenhuma")\nAvisos enviados para você: \(.avisos // 0)"'; echo "Número dos avisos: ${AVISO_NUMERO:-não definido}";;
  avisar)
    n="${2:-}"; n="${n//[^0-9]/}"; [[ "$n" =~ ^55[0-9]{10,11}$ ]] || { echo "Uso: nexa-wpp avisar 55DDDNUMERO"; exit 1; }
    sed -i '/^AVISO_NUMERO=/d' .env; echo "AVISO_NUMERO=$n" >> .env; docker compose up -d filtro 2>&1 | tail -1; echo "Pronto: a NEXA só envia avisos para $n.";;
  codigo) printf '%s' "$TOKEN_ENVIO" | sha256sum | cut -d' ' -f1;;
  desconectar) api -X DELETE "$A/instance/logout/$N" >/dev/null || true; echo "Desconectado. O número volta ao que era antes.";;
  *) echo "Uso: nexa-wpp conectar | grupos | status | avisar <numero> | codigo | desconectar";;
esac
E
chmod 755 /usr/local/bin/nexa-wpp
echo "3/4 Baixando e ligando (pode levar alguns minutos)"
docker compose up -d --quiet-pull 2>&1 | tail -3
docker compose restart filtro >/dev/null 2>&1
echo "4/4 Conferindo"
for i in $(seq 1 60); do curl -fsS -m 3 http://127.0.0.1:18080/ >/dev/null 2>&1 && ok=1 && break; sleep 3; done
[ "${ok:-}" = 1 ] || { echo "A Evolution não respondeu. Me mande esta mensagem."; exit 1; }
echo; echo "Tudo instalado."; nexa-wpp status | sed -n 1p; echo "Código deste servidor (não é senha): $(nexa-wpp codigo)"
