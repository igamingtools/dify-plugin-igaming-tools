# iGaming Tools for Dify

**Author:** igamingtools · **Version:** 0.0.1 · **Type:** tool · **Source:** [github.com/igamingtools/dify-plugin-igaming-tools](https://github.com/igamingtools/dify-plugin-igaming-tools)

[iGaming Tools](https://i-gaming.tools/) is a data API for the slot game industry. It publishes slot specifications
(RTP versions, volatility, max win, bonus buy options and their cost), game studio profiles with their licensing,
gambling regulators and industry news as JSON. This plugin brings its [REST API](https://i-gaming.tools/docs/) to
Dify, so an agent can answer questions about slot games and a workflow can pull the data into reports.

iGaming Tools is a data publisher. It does not run games or take bets, and the plugin only reads catalogue data.

## Tools

| Tool | What it does |
|---|---|
| Search slots | Slots by name, studio, category, default RTP range, volatility, mechanic, bonus buy and release date |
| Get a slot | One slot's RTP versions, volatility, max win, bet limits, bonus buy options and cost, features and themes |
| List studios | Slot studios by name or country |
| Get a studio | One studio's headquarters, offices, licences, public company contacts and counts of slots, news and jobs |
| List regulators | Gambling regulators by name or country |
| List industry news | News from studio and regulator websites, newest first, optionally for one studio or regulator |

Every tool is read-only. It returns a one-line summary as text and the API's answer as JSON (Get a slot returns the
slot record and leaves out media links and the raw spec sheet). List tools return `results` and `next_cursor`: to
get the next page, call the tool again with the same filters and that cursor.

## Setup

1. Create a free account at [i-gaming.tools](https://i-gaming.tools/) and confirm your email. No card is needed.
2. In your dashboard at [i-gaming.tools/account/](https://i-gaming.tools/account/), create an API key and copy it. The
   key is shown only once ([authentication](https://i-gaming.tools/docs/authentication/)).
3. In Dify, install **iGaming Tools** from the Marketplace, open **Tools → iGaming Tools → Authorize** and paste the key.
   Dify checks it against the API when you save it.

The free key comes with a monthly request allowance, described on the [pricing page](https://i-gaming.tools/pricing/).
When the allowance or the per-minute limit is reached, tools fail with the API's own message (HTTP 402 or 429).

The plugin talks to one host only, `i-gaming.tools`, over HTTPS.

## Using it

**In an agent**, add the tools you need. Some example requests:

- "Which Pragmatic Play slots released this year have a bonus buy and a default RTP above 96%?"
- "What RTP versions does Gates of Olympus come in?"
- "Where is Pragmatic Play licensed, and what did it announce recently?"
- "List the regulators in Malta."

**In a workflow**, use a tool node per call, for example: List industry news for one studio → LLM (summarise the week) → End.
Slugs for Get a slot and Get a studio come from the search and list tools.

## Links

- [API documentation](https://i-gaming.tools/docs/) and [OpenAPI schema](https://i-gaming.tools/docs/openapi.json)
- [MCP server](https://i-gaming.tools/docs/mcp/) for assistants that speak MCP
- Support: [hello@i-gaming.tools](mailto:hello@i-gaming.tools)
