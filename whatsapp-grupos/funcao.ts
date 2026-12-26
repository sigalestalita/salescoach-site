// wpp-grupos: recebe da VPS a lista de grupos e as mensagens. Guarda só os grupos liberados.
import { createClient } from "npm:@supabase/supabase-js@2.45.4";

const db = createClient(Deno.env.get("SUPABASE_URL")!, Deno.env.get("SUPABASE_SERVICE_ROLE_KEY")!, { auth: { persistSession: false } });
const resp = (s: number, o: unknown = {}) => new Response(JSON.stringify(o), { status: s, headers: { "content-type": "application/json" } });
const corta = (v: unknown, n: number) => (typeof v === "string" && v ? v.slice(0, n) : null);
const hash = async (t: string) => [...new Uint8Array(await crypto.subtle.digest("SHA-256", new TextEncoder().encode(t)))].map((b) => b.toString(16).padStart(2, "0")).join("");
const GRUPO = /^[0-9-]{5,40}@g\.us$/;

async function autorizado(req: Request) {
  const t = req.headers.get("x-nexa-token") ?? "";
  if (t.length !== 64) return false;
  const { data } = await db.from("wpp_config").select("token_hash").maybeSingle();
  return !!data && data.token_hash === (await hash(t));
}

// Leitura de um arquivo com chave de uso único (criada no banco, em wpp_leituras)
async function ler(req: Request) {
  const t = req.headers.get("x-nexa-leitura") ?? "";
  if (!/^[0-9a-f]{64}$/.test(t)) return resp(401);
  const { data: l } = await db.from("wpp_leituras").delete().eq("token_hash", await hash(t)).gt("expira_em", new Date().toISOString()).select("arquivo").maybeSingle();
  if (!l) return resp(401);
  const { data, error } = await db.storage.from("wpp-arquivos").download(l.arquivo);
  if (error || !data) return resp(404);
  return new Response(data, { headers: { "content-type": "application/octet-stream", "content-disposition": "attachment", "cache-control": "no-store", "x-content-type-options": "nosniff" } });
}

const comResposta = (a: { id: number; texto: string; resposta: string | null }) => !a.resposta ? a.texto
  : `${a.texto}\n\n*Resposta sugerida para o grupo:*\n${a.resposta}\n\nPara eu mandar assim, responda: *OK ${a.id}*\nPara mandar outro texto: *TROCA ${a.id}: seu texto*\nPara não mandar nada: *NÃO ${a.id}*`;

// Resposta da pessoa responsável ao aviso. A VPS só repassa se veio do número fixado nela.
async function comando(j: any) {
  const agora = new Date().toISOString(), codigo = Number.isInteger(j.codigo) ? j.codigo : null;
  let q = db.from("wpp_avisos").select("id, resposta, grupo_id, wpp_grupos(nome, ativo)").eq("resposta_situacao", "aguardando").gt("criado_em", new Date(Date.now() - 24 * 3600e3).toISOString());
  if (codigo !== null) q = q.eq("id", codigo);
  const { data, error } = await q.order("id").limit(5);
  if (error) return resp(500);
  if (!data.length) return resp(200, codigo === null ? {} : { dizer: `Não achei a resposta ${codigo} esperando. Ela já foi mandada, cancelada ou passou de 24 horas.` });
  if (data.length > 1) return resp(200, { dizer: `Tem mais de uma resposta esperando: ${data.map((d) => d.id).join(", ")}. Me diz o número junto, por exemplo: OK ${data[0].id}` });
  const a = data[0], g = a.wpp_grupos as any, final = j.tipo === "ok" ? a.resposta : j.tipo === "troca" ? corta(j.texto, 2000) : null;
  if (j.tipo !== "nao" && !final) return resp(400);
  if (j.tipo !== "nao" && !g?.ativo) return resp(200, { dizer: "Esse grupo não está liberado, então não mandei nada." });
  const { data: feito } = await db.from("wpp_avisos").update({ resposta_situacao: j.tipo === "nao" ? "cancelada" : "aprovada", resposta_final: final, respondida_em: agora }).eq("id", a.id).eq("resposta_situacao", "aguardando").select("id");
  if (!feito?.length) return resp(200, {}); // outra mensagem igual já cuidou disso
  return resp(200, j.tipo === "nao" ? { dizer: `Combinado, não mando a resposta ${a.id}.` } : { id: a.id, grupo: a.grupo_id, nome: g.nome, texto: final });
}

Deno.serve(async (req) => {
  if (req.method === "GET") return await ler(req);
  if (req.method !== "POST") return resp(405);
  if (!(await autorizado(req))) return resp(401);
  let j; try { j = await req.json(); } catch { return resp(400); }

  if (j.acao === "grupos" && Array.isArray(j.grupos)) {
    const linhas = j.grupos.filter((g: any) => GRUPO.test(g?.id)).slice(0, 2000)
      .map((g: any) => ({ id: g.id, nome: corta(g.nome, 200), pessoas: Number.isInteger(g.pessoas) ? g.pessoas : null, visto_em: new Date().toISOString() }));
    if (linhas.length) { const { error } = await db.from("wpp_grupos").upsert(linhas); if (error) return resp(500); } // não mexe em "ativo"
    return resp(200, { grupos: linhas.length });
  }

  if (j.acao === "mensagem" && j.mensagem) {
    const m = j.mensagem;
    if (!GRUPO.test(m.grupo) || !corta(m.id, 120)) return resp(400);
    const { data: g, error: eg } = await db.from("wpp_grupos").select("ativo").eq("id", m.grupo).maybeSingle();
    if (eg) return resp(500);
    if (!g?.ativo) return resp(200, { guardada: false });
    let arquivo: string | null = null;
    if (typeof m.base64 === "string" && m.base64) {
      const bytes = Uint8Array.from(atob(m.base64), (c) => c.charCodeAt(0));
      const ext = (/\.([a-z0-9]{1,8})$/i.exec(m.arquivo_nome ?? "")?.[1] ?? String(m.mime ?? "").split(";")[0].split("/")[1] ?? "bin").replace(/[^a-z0-9]/gi, "").slice(0, 8) || "bin";
      arquivo = `${m.grupo.replace(/[^0-9-]/g, "")}/${String(m.id).replace(/[^\w-]/g, "")}.${ext.toLowerCase()}`;
      const { error } = await db.storage.from("wpp-arquivos").upload(arquivo, bytes, { contentType: String(m.mime ?? "application/octet-stream").split(";")[0], upsert: true });
      if (error) return resp(500);
    }
    const { error } = await db.from("wpp_mensagens").upsert({
      id: String(m.id).slice(0, 120), grupo_id: m.grupo, autor: corta(m.autor, 80), autor_nome: corta(m.autor_nome, 120), do_time: m.do_time === true,
      tipo: corta(m.tipo, 20) ?? "outro", texto: corta(m.texto, 20000), arquivo, arquivo_nome: corta(m.arquivo_nome, 200), mime: corta(m.mime, 100),
      arquivo_grande: m.arquivo_grande === true, responde_a: corta(m.responde_a, 120), enviada_em: new Date((Number(m.enviada_em) || Date.now() / 1000) * 1000).toISOString(),
    }, { onConflict: "grupo_id,id", ignoreDuplicates: true });
    return error ? resp(500) : resp(200, { guardada: true });
  }
  // Avisos para a pessoa responsável: a VPS busca aqui e envia só para o número fixado nela
  if (j.acao === "avisos") {
    const parado = new Date(Date.now() - 5 * 60e3).toISOString();
    const { data } = await db.from("wpp_avisos").select("id, texto, tentativas, resposta").lt("tentativas", 3)
      .or(`situacao.eq.pendente,and(situacao.eq.enviando,atualizado_em.lt.${parado})`).order("id").limit(3);
    for (const a of data ?? []) await db.from("wpp_avisos").update({ situacao: "enviando", tentativas: a.tentativas + 1, atualizado_em: new Date().toISOString() }).eq("id", a.id);
    return resp(200, { avisos: (data ?? []).map((a) => ({ id: a.id, texto: comResposta(a) })) });
  }
  if (j.acao === "aviso_resultado" && Number.isInteger(j.id)) {
    const { data: a } = await db.from("wpp_avisos").select("tentativas, resposta").eq("id", j.id).maybeSingle();
    if (a) await db.from("wpp_avisos").update({ ...(j.ok === true && a.resposta ? { resposta_situacao: "aguardando" } : {}), situacao: j.ok === true ? "enviado" : a.tentativas >= 3 ? "falhou" : "pendente", atualizado_em: new Date().toISOString() }).eq("id", j.id);
    return resp(200);
  }
  if (j.acao === "comando" && ["ok", "troca", "nao"].includes(j.tipo)) return await comando(j);
  if (j.acao === "comando_resultado" && Number.isInteger(j.id)) {
    const { data: a } = await db.from("wpp_avisos").update({ resposta_situacao: j.ok === true ? "enviada" : "falhou" }).eq("id", j.id).eq("resposta_situacao", "aprovada").select("grupo_id, resposta_final").maybeSingle();
    if (a && j.ok === true && corta(j.msg, 120)) await db.from("wpp_mensagens").upsert({ id: corta(j.msg, 120), grupo_id: a.grupo_id, autor_nome: "NEXA", do_time: true, tipo: "texto", texto: a.resposta_final, situacao: "triada", enviada_em: new Date().toISOString() }, { onConflict: "grupo_id,id", ignoreDuplicates: true });
    return resp(200);
  }
  return resp(400);
});
