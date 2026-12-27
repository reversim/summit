# Reversim Summit MCP server

A read-only MCP server for the talks of all Reversim Summits. No login.
It is a Cloudflare Worker with no dependencies and no database.

- `src/server.js`: the tools and the protocol. It has no Cloudflare parts.
- `src/index.js`: the Worker entry. It puts `_wiki/talks.jsonl` in the bundle.
- Transcripts and topic pages come from `https://summit.reversim.com` at the time of the call.

## Test

```sh
node --test mcp/test/server.test.js
```

## Deploy

```sh
cd mcp
npx wrangler@4 deploy
```

The address is `https://summit-mcp.reversim.com/mcp`. The first deploy makes the DNS record.
Deploy again after `_wiki/talks.jsonl` changes, because the talk data is in the bundle.

## MCP Registry

`server.json` is the entry for the [official registry](https://registry.modelcontextprotocol.io), with the name `com.reversim/summit`.
Deploy the server before you publish the entry. The registry needs a proof that you own `reversim.com`.
The steps below use a DNS record. The podcast is already published with an HTTP proof and needs no DNS change.
Read `HANDOFF.md` (open step 1) before you start: the HTTP proof is simpler, but it needs a different name.

1. Install the tools and make a key. Keep the key out of the repo.

   ```sh
   brew install mcp-publisher openssl@3
   SSL="$(brew --prefix openssl@3)/bin/openssl"
   $SSL genpkey -algorithm Ed25519 -out ~/reversim-mcp-key.pem
   echo "v=MCPv1; k=ed25519; p=$($SSL pkey -in ~/reversim-mcp-key.pem -pubout -outform DER | tail -c 32 | base64)"
   ```

2. In Cloudflare, add a TXT record on `reversim.com` (name `@`) with the text from step 1. Wait some minutes.

3. Log in and publish.

   ```sh
   cd mcp
   MCP_PRIVATE_KEY="$($SSL pkey -in ~/reversim-mcp-key.pem -noout -text | sed -n '/priv:/,/pub:/p' | sed '1d;$d' | tr -d ' :\n')" \
     mcp-publisher login dns --domain reversim.com
   mcp-publisher publish
   ```

To publish a new version, change `VERSION` in `src/server.js` and `version` in `server.json`. A test checks that they are equal.
