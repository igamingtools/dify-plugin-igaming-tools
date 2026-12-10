# Privacy

This plugin connects a Dify workspace to the iGaming Tools API at `i-gaming.tools`. The full privacy policy of the
service is at [i-gaming.tools/privacy](https://i-gaming.tools/privacy/).

## What the plugin sends

- **Your API key**, as an `Authorization: Token …` header on every request. Dify stores it as an encrypted credential
  of your workspace. The plugin itself stores nothing and never puts the key into a message, a log line or an error.
- **The tool's inputs**: search text, filters (studio, category, volatility, mechanic, RTP range, dates, language),
  slugs and paging cursors.
- The plugin's name and version in the `User-Agent` header.

The plugin collects and stores no user data of its own and sends nothing beyond the three items above. Tool inputs are
whatever the agent or workflow passes in, so they reach the API as written. The plugin only reads public catalogue
data: slot games, studios, regulators and news articles.

## What comes back

Catalogue records as JSON, which Dify shows to the model or passes on to later workflow nodes. They contain nothing
about you. Records are compiled from public sources: studio profiles can list public company contact points, and news
articles can name people, as the original articles do.

## How it is used

Requests are tied to the account that owns the API key, which is how usage counts against that account's monthly
allowance. iGaming Tools keeps server logs (IP address, browser) for security and debugging. It does no advertising or
profiling and does not sell data. Retention and your rights are described in the
[privacy policy](https://i-gaming.tools/privacy/).

## Contact

[hello@i-gaming.tools](mailto:hello@i-gaming.tools)
