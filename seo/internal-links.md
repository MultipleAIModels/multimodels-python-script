# Internal Linking Map — AblitModels

Use descriptive anchor text. Link related pages naturally and make the main product pages easy to discover from the homepage, navigation and footer.

> **Route note:** The paths below are recommended URL targets based on AblitModels' known product structure. Confirm each route against the deployed Next.js app before publishing links. Do not publish links to routes that do not exist.

## Website hub

`/` (homepage) should link to:

- `/models` — AI model catalog
- `/pricing` — pay-as-you-go pricing, balance and usage information
- `/docs` — developer documentation
- `/docs/quickstart` — first API request
- `/docs/api-reference` — API endpoints and parameters
- `/about` — what AblitModels is
- `/contact` — support and business contact
- `/privacy` — privacy policy
- `/terms` — terms of service
- `/sign-in` — account sign-in

If the actual app uses different route names, update this map to match the deployed routes.

## Main page link map

| From | To | Suggested anchor |
|---|---|---|
| Homepage | `/models` | Explore available AI models |
| Homepage | `/pricing` | View pay-as-you-go pricing |
| Homepage | `/docs` | Read the API documentation |
| Homepage | `/docs/quickstart` | Make your first API request |
| Homepage | `/about` | About AblitModels |
| Homepage | `/contact` | Contact AblitModels |
| Homepage | `/privacy` | Privacy Policy |
| Homepage | `/terms` | Terms of Service |
| Homepage | `/sign-in` | Sign in to your account |
| Models | `/pricing` | Understand model pricing |
| Models | `/docs/quickstart` | Use a model through the API |
| Models | `/docs/api-reference` | API reference |
| Pricing | `/models` | Compare available models |
| Pricing | `/docs/quickstart` | Get started with the API |
| Pricing | `/sign-in` | Sign in to manage your balance |
| Docs | `/models` | Browse available models |
| Docs | `/pricing` | Review usage-based pricing |
| Quickstart | `/docs/api-reference` | Explore API parameters |
| Quickstart | `/models` | Choose a model |
| Quickstart | `/pricing` | Understand usage charges |
| About | `/models` | Explore the model catalog |
| About | `/docs` | Read developer documentation |
| Contact | `/about` | Learn about AblitModels |

## Documentation structure

If the documentation is maintained as Markdown files, use a structure such as:

- `docs/01-overview.md`
- `docs/02-model-catalog.md`
- `docs/03-quickstart.md`
- `docs/04-api-compatibility.md`
- `docs/05-api-reference.md`
- `docs/06-pricing-and-balance.md`
- `docs/07-api-keys.md`
- `docs/08-use-cases.md`
- `docs/09-faq.md`
- `docs/10-troubleshooting.md`

Suggested cross-links:

- Overview → model catalog, quickstart, pricing
- Model catalog → quickstart, API reference, pricing
- Quickstart → API keys, model catalog, API reference
- API compatibility → quickstart, API reference, troubleshooting
- API reference → model catalog, API keys, troubleshooting
- Pricing and balance → model catalog, API keys, FAQ
- API keys → quickstart, pricing, troubleshooting
- Use cases → model catalog, quickstart
- FAQ → overview, pricing, API keys, troubleshooting
- Troubleshooting → quickstart, API reference, contact

## Product positioning and linking rules

- Describe AblitModels as a platform that provides access to multiple AI models, including abliterated models where available.
- Link the phrase **AI model catalog** to `/models`.
- Link **AblitModels API** or **API documentation** to `/docs`.
- Link **pay-as-you-go pricing** to `/pricing`.
- Link **create an API key** to the actual API-key setup page after confirming its route.
- Do not claim that every listed model is abliterated.
- Do not link to unrelated third-party repositories, Telegram channels or bots unless they are official AblitModels resources and are actively maintained.

## Rules

- Use one contextual link per concept per page where practical.
- Avoid repeating the same exact anchor dozens of times.
- Use descriptive anchors that explain the destination.
- Link to real, working URLs only.
- Check internal links after route changes and before each release.
