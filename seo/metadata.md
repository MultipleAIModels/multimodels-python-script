# Metadata — AblitModels

Copy-ready metadata guidance for the AblitModels website and its official GitHub repository.

> **Important:** Confirm the actual GitHub repository URL, social profile URLs, image asset paths and deployed page routes before publishing. Do not use placeholder or unverified profile links as real company profiles.

## Brand and repository

**Brand name:** `AblitModels`

**Suggested repository name:** `ablitmodels`

**Suggested GitHub description:**

> AblitModels provides one API for accessing multiple AI models, including abliterated models where available. Built for developers who want a unified way to explore and use different AI models.

**Website:**

`https://ablitmodels.com/`

**Suggested GitHub topics:**

```text
ablitmodels
ai-models
multiple-ai-models
unified-ai-api
ai-api
llm-api
abliterated-models
uncensored-ai-models
openai-compatible
ai-model-provider
llm-gateway
developer-tools
api-integration
pay-as-you-go
```

Keep only topics that accurately describe the live product and repository.

## Homepage metadata

**Title (recommended, under 60 characters):**

`AblitModels — One API, Multiple AI Models`

**Meta description (recommended, under 160 characters):**

`Access multiple AI models, including abliterated models where available, through one unified API. Explore models and build with AblitModels.`

**Canonical:**

`https://ablitmodels.com/`

## Open Graph

- `og:title`: `AblitModels — One API, Multiple AI Models`
- `og:description`: `Explore and access multiple AI models, including abliterated models where available, through the AblitModels API.`
- `og:url`: `https://ablitmodels.com/`
- `og:image`: `https://ablitmodels.com/REPLACE-WITH-VERIFIED-SOCIAL-IMAGE-PATH`
- `og:type`: `website`
- `og:site_name`: `AblitModels`

Replace the image path with the actual deployed social preview image.

## Twitter / X metadata

- `twitter:card`: `summary_large_image`
- `twitter:title`: `AblitModels — One API, Multiple AI Models`
- `twitter:description`: `One unified API for multiple AI models, including abliterated models where available.`
- `twitter:image`: Use the verified Open Graph image URL.

## Suggested page-specific metadata

Use unique titles and descriptions for each real page. These are suggested routes; align them with the deployed app.

| Page | Suggested title | Suggested description |
|---|---|---|
| `/` | AblitModels — One API, Multiple AI Models | Access multiple AI models, including abliterated models where available, through one unified API. |
| `/models` | AI Model Catalog — AblitModels | Explore available AI models and abliterated variants, with model details and availability. |
| `/pricing` | API Pricing and Usage — AblitModels | Understand AblitModels balance, API usage charges and pay-as-you-go pricing. |
| `/docs` | API Documentation — AblitModels | Learn how to authenticate, select models and integrate the AblitModels API. |
| `/docs/quickstart` | API Quickstart — AblitModels | Create an API key, configure your client and send your first API request. |
| `/about` | About AblitModels | Learn about AblitModels and its unified access to multiple AI models. |
| `/contact` | Contact AblitModels | Contact the AblitModels team for product and account support. |

Do not publish metadata for routes that do not exist.

## Organization profile

**Display name:** `AblitModels`

**Short bio:**

> One API for multiple AI models, including abliterated models where available. Built for developers.

**Website:** `https://ablitmodels.com/`

**Official profile links:**

Add only verified profiles owned or operated by AblitModels:

- GitHub: `REPLACE-WITH-OFFICIAL-GITHUB-URL`
- X: `REPLACE-WITH-OFFICIAL-X-URL`
- LinkedIn: `REPLACE-WITH-OFFICIAL-LINKEDIN-URL`
- Hugging Face: `REPLACE-WITH-OFFICIAL-HUGGING-FACE-SPACE-OR-ORG-URL`

Use these verified URLs in the Organization JSON-LD `sameAs` array. Remove any profile that does not exist or is not official.

## Suggested image alt text

**Homepage social preview:**

`AblitModels — one API for multiple AI models`

**Organization logo:**

`AblitModels logo`

Write alt text that describes the actual image. Do not list model providers or features that are not shown or supported.

## Suggested Organization JSON-LD

Replace the profile placeholders with verified URLs. Add a contact email only if it is a monitored public support address.

```json
{
  "@context": "https://schema.org",
  "@type": "Organization",
  "name": "AblitModels",
  "url": "https://ablitmodels.com/",
  "description": "A platform providing access to multiple AI models, including abliterated models where available, through a unified API.",
  "sameAs": [
    "REPLACE-WITH-OFFICIAL-GITHUB-URL",
    "REPLACE-WITH-OFFICIAL-X-URL",
    "REPLACE-WITH-OFFICIAL-LINKEDIN-URL",
    "REPLACE-WITH-OFFICIAL-HUGGING-FACE-URL"
  ]
}
```

Remove all placeholder URLs before deployment. Add `email` or `contactPoint` only when the contact details are confirmed.

## Consistency rules

- Use **AblitModels** consistently as the brand name.
- Use **One API, Multiple AI Models** as the main positioning phrase.
- Describe the platform as providing multiple AI models and abliterated models where available.
- Explain the API compatibility accurately and only claim compatibility that has been tested.
- Describe billing as balance-based, pay-as-you-go usage; do not describe it as a monthly subscription.
- Explain the API-key creation payment and balance top-up process on the pricing page.
- Do not claim AblitModels owns the underlying models.
- Do not claim every model is abliterated or guaranteed to avoid refusals.
