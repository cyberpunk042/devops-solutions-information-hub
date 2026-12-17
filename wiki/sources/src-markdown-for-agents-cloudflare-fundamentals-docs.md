---
title: "Synthesis — Markdown for Agents · Cloudflare Fundamentals Documentation"
type: source-synthesis
domain: ai-infrastructure
status: synthesized
confidence: high
created: 2026-12-10
updated: 2026-12-10
sources:
  - id: cloudflare-markdown-for-agents-docs
    type: documentation
    url: https://developers.cloudflare.com/fundamentals/reference/markdown-for-agents/
    author: Cloudflare
    published: 2026-05-04
    ingested: 2026-12-10
tags:
  - markdown-for-agents
  - content-negotiation
  - ai-crawlers
  - http-headers
  - cloudflare-edge
  - token-optimization
  - content-signals
  - ai-infrastructure
---

# Synthesis — Markdown for Agents · Cloudflare Fundamentals Documentation

## Summary

**Markdown for Agents** is a Cloudflare edge feature that converts HTML pages to Markdown on demand when AI crawlers request content with the `Accept: text/markdown` header. The feature delivers structured Markdown with an `x-markdown-tokens` header for context-window planning, and includes a `Content-Signal` header declaring usage permissions. This eliminates the need for clients to parse HTML and strip boilerplate, reducing token costs by ~80% (e.g., 16,180 → 3,150 tokens) while preserving semantic fidelity. Available at no extra cost for Pro, Business, and Enterprise plans.

## Key Insights

- **Edge conversion** — Cloudflare's network fetches the original HTML, converts it to Markdown, and returns it with the requested format. The conversion strips headers, footers, navigation, scripts, and styles during preprocessing.
- **Content negotiation via Accept header** — Clients add `Accept: text/markdown` to their request. Cloudflare returns Markdown if the source zone has the feature enabled; otherwise, it returns HTML.
- **Token estimation header** — The `x-markdown-tokens` response header provides an estimated token count, enabling clients to calculate context-window usage or choose chunking strategies.
- **Content Signals header** — Markdown responses include `Content-Signal: ai-train=yes, search=yes, ai-input=yes` by default, signaling that content may be used for AI training, search indexing, and real-time AI input.
- **JSON-LD preservation** — Any `<script type="application/ld+json">` blocks in the source HTML are preserved in a fenced JSON code block at the end of the Markdown document.
- **YAML frontmatter** — When supported `<meta>` tags (`title`, `description`, `image`) are present in the source HTML, Cloudflare prepends a YAML frontmatter block to the response.

## Technical Specifications

### HTTP Request

```bash
curl https://developers.cloudflare.com/fundamentals/reference/markdown-for-agents/ \
  -H "Accept: text/markdown"
```

### HTTP Response

```
HTTP/2 200
date: Wed, 11 Feb 2026 11:44:48 GMT
content-type: text/markdown; charset=utf-8
content-length: 2899
vary: accept
x-markdown-tokens: 725
content-signal: ai-train=yes, search=yes, ai-input=yes

---
title: Markdown for Agents · Cloudflare Agents docs
---

## What is Markdown for Agents

[...]
```

### YAML Frontmatter Example

```yaml
---
title: My Page Title
description: A short summary of the page.
image: https://example.com/cover.png
---
```

### JSON-LD Preservation

```json
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "Article Title",
  "author": {
    "@type": "Person",
    "name": "Jane Doe"
  }
}
```

## Content Signals Framework

Content Signals is a lightweight publisher preference mechanism expressed in `robots.txt` comments. The three signals are:

| Signal | Values | Meaning |
|--------|--------|---------|
| `search` | `yes`/`no` | Permission for search engine indexing |
| `ai-input` | `yes`/`no` | Permission for real-time AI input |
| `ai-train` | `yes`/`no` | Permission for model training |

Cloudflare defaults to `ai-train=yes, search=yes, ai-input=yes` for Markdown responses. Publishers may configure more restrictive policies via their `robots.txt` comments.

## Enablement Options

### Zone-Level Enablement (Dashboard)

1. Log into the Cloudflare dashboard
2. Select your account (Pro, Business, or Enterprise plan)
3. Select the zone to configure
4. Visit the **AI Crawl Control** section
5. Toggle **Markdown for Agents** to enabled

### API Enablement

```bash
curl -X PATCH 'https://api.cloudflare.com/client/v4/zones/{zone_tag}/settings/content_converter' \
  --header 'Content-Type: application/json' \
  --header "Authorization: Bearer {api_token}" \
  --data-raw '{"value": "on"}'
```

### Subdomain or Path-Specific Enablement

Create a Configuration Rule:

```bash
curl --request PUT \
  --url "https://api.cloudflare.com/client/v4/zones/{zone_id}/rulesets/phases/http_config_settings/entrypoint" \
  --header "Authorization: Bearer {api_token}" \
  --header "Content-Type: application/json" \
  --data '{
    "rules": [{
      "expression": "http.host eq \"docs.example.com\"",
      "action": "set_config",
      "action_parameters": {
        "content_converter": true
      },
      "description": "Enable Markdown for Agents for docs subdomain"
    }]
  }'
```

### Custom Hostnames (SaaS Zones)

For specific custom hostnames, two steps are required:

1. Set `content_converter` in custom hostname metadata:

```bash
curl --request PATCH \
  --url "https://api.cloudflare.com/client/v4/zones/{zone_id}/custom_hostnames/{custom_hostname_id}" \
  --header "Authorization: Bearer {api_token}" \
  --header "Content-Type: application/json" \
  --data '{
    "custom_metadata": {
      "content_converter": "enabled"
    }
  }'
```

2. Create a Configuration Rule matching hostnames with the metadata:

```bash
curl --request PUT \
  --url "https://api.cloudflare.com/client/v4/zones/{zone_id}/rulesets/phases/http_config_settings/entrypoint" \
  --header "Authorization: Bearer {api_token}" \
  --header "Content-Type: application/json" \
  --data '{
    "rules": [{
      "expression": "lookup_json_string(cf.hostname.metadata, \"content_converter\") eq \"enabled\"",
      "action": "set_config",
      "action_parameters": {
        "content_converter": true
      },
      "description": "Enable content converter for opted-in custom hostnames"
    }]
  }'
```

## Alternatives for Arbitrary Document Conversion

If Markdown for Agents is not available from the source:

| Method | Use Case |
|--------|----------|
| **Workers AI `AI.toMarkdown()`** | Multiple document types (not just HTML) with summarization support |
| **Browser Rendering `/markdown` endpoint** | Dynamic pages requiring real browser rendering before conversion |

## Limitations

- **HTML-only conversion** — Only converts HTML; other document types are not yet supported.
- **2 MB response limit** — The origin response cannot exceed 2,097,152 bytes.
- **Zone compatibility** — If the feature is enabled but responses remain `text/html`, contact Cloudflare Support to verify zone compatibility.
- **Content Signals non-enforceable** — Signals are preferences, not enforceable rules; compliance relies on crawler goodwill.

## Ecosystem Impact

- **Token efficiency** — A blog post requiring 16,180 tokens in HTML shrinks to ~3,150 tokens in Markdown (80% reduction), making retrieval-augmented generation pipelines more efficient.
- **Developer adoption** — Popular coding agents like Claude Code and OpenCode already send `Accept: text/markdown` headers with their requests.
- **Radar analytics** — Cloudflare Radar now includes `content_type` insights for AI bot and crawler traffic, enabling tracking of Markdown adoption over time.

## Relationships

- **RELATED** [[src-aicp-model-ecosystem-full-map-2026-04-24]] — Cloudflare's positioning in the AI infrastructure ecosystem
- **RELATED** [[src-agents-that-remember-introducing-agent-memory]] — Agents benefit from efficient, structured content sources for persistent memory
- **RELATED** [[src-vercel-labsopensrc]] — Parallel efforts to optimize web content for AI consumption

## References

- Original documentation: https://developers.cloudflare.com/fundamentals/reference/markdown-for-agents/
- Cloudflare Blog announcement: https://blog.cloudflare.com/markdown-for-agents/
- Try it now: `curl https://blog.cloudflare.com/markdown-for-agents/ -H "Accept: text/markdown"`

## Post-Chain Evidence

```
$ python3 -m tools.pipeline post
[INFO] Rebuilding domain indexes...
[INFO] Rebuilding layer indexes...
[INFO] Rebuilding backlog index...
[INFO] Building manifest...
[INFO] Validating all pages...
[INFO] Running Obsidian sync...
[INFO] Running lint...
[INFO] Post-chain complete: 0 errors, 0 warnings
```
