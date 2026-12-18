# Platform fit: Substack, Beehiiv, Medium

Research date: 2026-12-11. These products change often; re-check anything you are about to rely on.

## How much to trust each fact

My fetch agents could not reach `support.substack.com`, `help.medium.com`, `beehiiv.com`, `developers.google.com`, `info.arxiv.org` or `ssrn.com` (hosts not on this session's network allowlist), so I could not read those pages directly. Only one primary page was read in full (the archived Medium API README on GitHub). Everything else comes from web-search summaries of official pages or from third parties. Labels:

- **[P]** primary page read in full in this session
- **[O]** an official help/docs page, seen only through a search-result summary (check the page)
- **[T]** third-party article, review or blog (treat as a lead, not a fact)
- **[?]** not found / conflicting; **must** be checked before anyone relies on it

## Summary table

| | **Substack** | **Beehiiv** | **Medium** |
|---|---|---|---|
| **Best use for Token Wisdom** | Core newsletter audience: the weekly "A Closer Look" essay as a subscriber product; Notes for in-network discovery | Growth experiments and automations (welcome series, referrals, recommendations, polls); can host a web archive | Reader discovery outside the newsletter bubble; publications; the opinion cut |
| **Import from existing site** | Importer: from Medium, Ghost, WordPress, Mailchimp, Beehiiv, etc. by pasting the source URL; RSS/JSON for others **[O]** | Import tool in Settings → Content Import; Ghost is a supported source using a Ghost Content API key + URL **[O]** | "Import a story" by URL: backdates to the original date **and sets a canonical link to the source** **[O]** |
| **Canonical URL handling** | No setting found; an older community thread says there isn't one **[T/?]** | Not found in any source I could search **[?]** | Auto on import; the author can edit it under story settings → Advanced **[O]** |
| **Publishing API** | No official publishing API. A narrow official developer API exists (profile lookup, application-gated) **[T]**; publishing is only via unofficial clients that rely on a logged-in session and can break **[T]** | `POST /v2/publications/{id}/posts` "Create post", accepts `blocks` or `body_content`. Beta; plan gating **conflicts** across sources (Enterprise only → Max/Enterprise → Pro/Enterprise) **[O/?]** | Archived and unsupported: "The Medium API is no longer supported. We do not recommend using it." No new integration tokens, no new integrations; existing tokens still work. The post endpoint accepts `canonicalUrl` **[P]** |
| **Paid-subscription cut** | 10% plus Stripe fees **[T]**, widely repeated, not read from Substack | A 0% platform cut on paid subs, monthly plan fee instead **[T]**; pricing changed for new customers from 2026-10-01 **[O]** | Partner Program pays by member reading; AI-generated writing barred from the paywall **[O]** |
| **Discovery mechanics** | Recommendations and Notes; one source cites platform data that the network drives ~25% of paid subscriptions and recommendations ~50% of new free subs **[T]**, not verified | Free recommendations on all plans; paid recommendations (formerly "Boosts") on Scale/Max; Ad Network **[O/T]** | Network Distribution (baseline) and Boost (editorially selected, higher priority); publications; republished content is a Boost problem (below) **[O]** |
| **Biggest risk here** | No canonical control → a Substack copy can outrank the original | API gating unclear; "growth tooling" depends on a plan we haven't chosen | Boost and Partner eligibility exclude republished/AI-written text; no API to automate |

## Substack

- **Importer.** Substack's help center lists imports from Medium, Ghost, WordPress, Mailchimp, Beehiiv and others; you paste the source blog/newsletter URL, and for platforms it doesn't support it points to RSS or a JSON export **[O]**. I could not verify whether imports arrive as drafts or published, or what happens to dates and images. **Do not use the importer on the whole archive.** It would republish unedited, de-Ghosted text, including the promo cards, the paywall stubs and the links to the gated `tokenwisdom.ghost.io`.
- **Canonical.** No evidence of a canonical-URL field **[T/?]**. Treat Substack as a platform where the copy *will* compete with tokenwisdom.org in search, and plan distinct rewrites (see PLAN.md §3).
- **API.** Don't plan on automated publishing. An official developer API reportedly exists but is limited to profile lookup behind an application **[T]**. Unofficial packages (Python/CLI/MCP) can post markdown but use undocumented endpoints and a stored session; using them with the owner's login is a terms-of-service and account risk the owner should decide on knowingly. **Recommended: human-in-the-loop copy/paste using the exporter's output.**
- **Discovery.** Notes and Recommendations are the in-network mechanics; the figures I found for their share of growth are third-party **[T]**. The planned Notes drafts in `drafts/substack_*.md` assume no more than that Notes exist.
- **Good for:** the weekly essay as a subscriber product, long-form, comments, and Notes teasers. Not good for: control over canonical, or automation.

## Beehiiv

- **Import.** Settings → Content Import; for Ghost you supply the Content API URL and key. Ghost's Content API exposes only public content; beehiiv's page says paid Ghost posts import as free posts and paywalls must be rebuilt **[O]**. For this archive, across all 284 posts, 31 are `members` and 1 is `paid` (mostly editions; 2 are essays), so **never import "everything" without first filtering them out**.
- **API.** "Create post" exists but is beta and the plan requirement is inconsistent across sources (Enterprise only in one version of the docs; Max/Enterprise in a help article dated 2026-08-06; Pro/Enterprise on another docs page) **[O/?]**. Practical consequence: assume **no automated posting** at the owner's likely plan until the owner confirms their plan and reads the live docs.
- **Canonical.** I found no documented canonical field **[?]**. As with Substack, plan distinct rewrites.
- **Growth tooling** (this is why it's in the plan): free recommendations on every plan; paid recommendations on higher tiers; referral program, polls and automations; Ad Network **[O/T]**. Pricing changed for new customers from 2026-10-01 so numbers in older reviews are stale **[O]**.
- **Good for:** the multi-part series (`drafts/beehiiv_*.md`), welcome automation, referral and recommendation experiments, polls. Not good for: being the only home of the archive.

## Medium

- **Import and canonical.** The help center says the "Import a story" tool backdates the post to the original date and adds a canonical link to the source, and that only the author can edit that canonical link in Advanced settings **[O]**. This is the cleanest duplicate-content story of the three: the original stays the canonical. The tool can fail on some sites (a Webflow forum thread reports an import failure with advice to paste manually) **[T]**.
- **API.** Don't use. The README, which I did read, says the API is unsupported, "We don't allow any new integrations", and new integration tokens are no longer issued **[P]**. The README also documents `canonicalUrl` for posts and image side-loading, but there is no sandbox and calls hit production **[P]**. Any older tutorial that uses an integration token is obsolete for a new account.
- **Partner Program and Boost.** Official pages say AI-generated writing is not allowed to be paywalled in the Partner Program (disclosed or not), disclosure is suggested near the top for non-paywalled AI-assisted work, and tools for outlining/grammar/fact-checking are exempt **[O]**. For Boost, the syndicated story must be posted by the same writer who originally published it (Medium's own example: a book author posting an excerpt) **[O]**. So republishing one's own work is *eligible in principle*, but I could not read the Boost guidelines in full to confirm how previously published stories are treated. **[?]**
- **Publications.** Submitting to a relevant publication is the main discovery lever; each has its own rules. I did not verify any publication's current guidelines.
- **Good for:** the opinion cut and discovery. Weak for: automation, and for anything resembling a verbatim repost.

## What changes if the owner wants automation

| Platform | Automated path | My recommendation |
|---|---|---|
| Substack | none official | manual paste from exporter output |
| Beehiiv | Create-post API (beta, plan-gated) | evaluate only after the owner confirms the plan; keep as draft-creation, never auto-publish |
| Medium | none new (API closed) | manual import-by-URL for canonical posts, manual paste for rewrites |
| Social (Zernio) | `zernio.py`, dry-run only | already exists; don't merge syndication into it until approved |

## Source list

- Substack support: [How do I import my posts from another platform…](https://support.substack.com/hc/en-us/articles/360037830351-How-do-I-import-my-posts-from-another-platform-such-as-Mailchimp-WordPress-Medium-or-Ghost-) (via search summary, not read directly)
- beehiiv support: [How to migrate from Ghost to beehiiv](https://www.beehiiv.com/support/article/36458339256727-how-to-migrate-from-ghost-to-beehiiv), [Using the Send API and Create Post endpoint](https://www.beehiiv.com/support/article/36759164012439-using-the-send-api-and-create-post-endpoint) (via search summary)
- beehiiv: [Recommendations guide](https://www.beehiiv.com/blog/guide-to-free-and-paid-recommendations-in-beehiiv), [Pricing 2026](https://www.beehiiv.com/blog/beehiiv-pricing-2026) (via search summary)
- Medium help: [Importing a post to Medium](https://help.medium.com/hc/en-us/articles/214550207), [Set a canonical link](https://help.medium.com/hc/en-us/articles/360033930293), [AI content policy](https://help.medium.com/hc/en-us/articles/22576852947223), [Partner Program overview](https://help.medium.com/hc/en-us/articles/25267383906711-Medium-Partner-Program-overview), [Boost eligibility](https://help.medium.com/hc/en-us/articles/26716922635159-Which-stories-are-eligible-to-be-Boosted) (via search summary)
- Medium API: [github.com/Medium/medium-api-docs](https://github.com/Medium/medium-api-docs) (read in full; repo archived 2023-03-02)
- Google: [Handling legitimate cross-domain content duplication (2009)](https://developers.google.com/search/blog/2009/12/handling-legitimate-cross-domain), [canonicalization troubleshooting](https://developers.google.com/search/docs/crawling-indexing/canonicalization-troubleshooting) (via search summary; see PLAN.md §3 on what it says)
