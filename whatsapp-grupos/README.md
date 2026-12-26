# Grupos de clientes no WhatsApp (só leitura)

Evolution API numa VPS, com o número atual da NEXA. Só envia duas coisas: avisos (`wpp_avisos`) para o número fixado na VPS com `nexa-wpp avisar <numero>` e, no grupo, a resposta sugerida que esse mesmo número aprovar no WhatsApp (`OK 12`, `TROCA 12: texto`, `NÃO 12`; vale 24 h, uma vez). O número não fica no repositório nem no banco.

- `instalar.sh`: instala na VPS e cria o comando `nexa-wpp` (conectar, grupos, status, codigo, desconectar). As chaves nascem e ficam na VPS; nenhuma porta fica aberta para a internet.
- `banco.sql` e `funcao.ts`: tabelas e função `wpp-grupos` do Supabase da NEXA (publicar com `verify_jwt` desligado; a função confere o token da VPS pelo SHA-256 em `wpp_config`).
- Conversa particular é descartada dentro da VPS. No banco, só entram grupos com `wpp_grupos.ativo = true`.
- O registro da Evolution fica desligado porque ela imprime todas as mensagens.
- Arquivo acima de 15 MB chega só como aviso.

Tabelas, bucket privado e função `wpp-grupos` publicados e testados no Supabase em 24/12/2026. Instalação, filtro e criação do QR code testados localmente. Falta: gravar o código da VPS em `wpp_config` e testar a leitura real dos grupos com o número em coexistência com o Compass.

## Ler fotos, áudios e arquivos

`python3 ler.py preparar <caminho em wpp_mensagens.arquivo>` mostra um SQL para rodar no banco; depois `python3 ler.py abrir` baixa e lê: áudio e vídeo transcritos localmente (faster-whisper), PDF, Word, Excel e PowerPoint em texto, fotos para olhar. No fim, `python3 ler.py limpar`. Cada chave vale para um arquivo, uma vez, por 15 minutos. A leitura fica gravada em `wpp_mensagens.conteudo`.
