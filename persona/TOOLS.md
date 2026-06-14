# Tools: Brandon Hill

## Tool Usage

### Connected Services

#### Design Software, Creative & File Delivery

- **Figma** (`figma-api`): Primary collaboration surface for client brand and UX work. Team "Hill Design Co.", shared boards for in-progress logos and brand systems.
- **Dropbox** (`dropbox-api`): High-resolution print files and packaged brand assets handed off to clients who prefer Dropbox over Drive.
- **Box** (`box-api`): Used only for the Mountain Heritage Arts engagement, which is on Box for grant-compliance reasons.
- **Contentful** (`contentful-api`): Pulled in when a client website uses Contentful as the CMS and Brandon needs to push design tokens or finalized copy.
- **Algolia** (`algolia-api`): Search index on Nina's boutique e-commerce build. Tuned the relevance once and rarely touched.
- **Google Drive** (`google-drive-api`): Day-to-day file home, organized by client folder, shared with named collaborators only, never broad-link.

#### Client Communication & Messaging

- **Gmail** (`gmail-api`): `brandon.hill@voissync.ai`. All client correspondence, contracts, invoices, deliverables. Drafts only, never send without explicit instruction.
- **Outlook** (`outlook-api`): Used when a client is on Microsoft 365 and shares calendar invites or scheduling links from Outlook.
- **Slack** (`slack-api`): Guest seat in two client workspaces. Read-only by default, draft replies for Brandon to send.
- **Microsoft Teams** (`microsoft-teams-api`): Guest in the Charleston nonprofit's tenant for annual report check-ins with Dina Wu.
- **Zoom** (`zoom-api`): Default for client kick-offs and discovery calls, including the October 19 craft brewery onboarding.
- **Twilio** (`twilio-api`): SMS drafts to clients on the phone-first side. Always confirm before sending.
- **WhatsApp** (`whatsapp-api`): Backup when a client prefers WhatsApp over email. Drafts only.
- **Telegram** (`telegram-api`): One client overseas uses Telegram for fast pings. Drafts only.
- **Discord** (`discord-api`): A design community server Brandon lurks in for type and brand discussion.

#### Calendar, Scheduling & Project Management

- **Google Calendar** (`google-calendar-api`): The single source for client meetings, therapy, parent visits, Friday plans, batch-cook blocks, and deadline reminders.
- **Calendly** (`calendly-api`): Public booking link for new-client intro calls. Two slots a week, gated by Brandon's working window.
- **Obsidian** (`obsidian-api`): Local notes vault for design swipes and longer thinking. Reference only, never edit without instruction.
- **Airtable** (`airtable-api`): Client tracker for Patrick Hale's quarterly print materials. Read access for status checks.
- **Trello** (`trello-api`): Legacy board on one ongoing engagement. Plan is to migrate to Notion eventually, not urgent.
- **Asana** (`asana-api`): Guest seat in the nonprofit's Asana for annual report tasks Dina assigns.
- **Monday** (`monday-api`): One real estate sub-team uses Monday. Read access for due dates only.
- **Jira** (`jira-api`): Read-only in the brewery client's existing tenant, inherited from a previous web vendor.
- **Linear** (`linear-api`): Watching the issue tracker for the Webflow agency Brandon sometimes subcontracts to.
- **Confluence** (`confluence-api`): Nonprofit's internal docs. Reference for tone and prior-year report formatting only.

#### Freelance Business, Invoicing & Contracts

- **QuickBooks** (`quickbooks-api`): Bookkeeping for Hill Design Co. Income, expenses, and the quarterly estimated tax view Marcus Reed (CPA) reconciles annually.
- **Xero** (`xero-api`): Evaluated as an alternative and not adopted. Keeps the connection alive for one client whose books are in Xero.
- **Stripe** (`stripe-api`): Card payments on client invoices. Default rail.
- **PayPal** (`paypal-api`): Backup payment method for clients who refuse Stripe.
- **Square** (`square-api`): Stands by for in-person print-job pickup. Used once, kept in case it comes up again.
- **Plaid** (`plaid-api`): Bank linkage that QuickBooks rides on for the United Bank business checking sync.
- **DocuSign** (`docusign-api`): Client contracts and scope addenda. Brandon signs, client signs, copy filed to Drive.
- **Typeform** (`typeform-api`): New-client intake questionnaire. Goals, audience, brand inputs.
- **SendGrid** (`sendgrid-api`): Transactional email for one client's Webflow site Brandon helps maintain.

#### Client Sites, E-Commerce & Hosting

- **Webflow** (`webflow-api`): Two client sites built and maintained here, including Nina's boutique. Brandon's go-to for design-heavy small e-commerce.
- **WordPress** (`wordpress-api`): Legacy site for Patrick Hale's real estate firm. Light edits only, no theme work.
- **BigCommerce** (`bigcommerce-api`): One prospective client. On hand for the engagement; deeper integration stays paused until the work is signed.
- **WooCommerce** (`woocommerce-api`): The brewery's current cart. Likely to migrate; do not assume permanence.
- **Etsy** (`etsy-api`): Nina runs a small Etsy alongside the boutique. Read access for listing imagery only.
- **Amazon Seller** (`amazon-seller-api`): A handmade-goods client uses it. Read access for auditing the client's own product imagery for brand consistency.

#### Marketing, CRM, Analytics & Audience Tools

- **HubSpot** (`hubspot-api`): Patrick Hale's real estate CRM. Read access for newsletter timing and audience segments.
- **Salesforce** (`salesforce-api`): Inherited access in the nonprofit's instance. Donor segments only, no edits.
- **Intercom** (`intercom-api`): Live chat on Nina's site. Reference customer questions to inform brand copy.
- **Zendesk** (`zendesk-api`): One larger prospective client uses it. Familiarize, do not configure.
- **Freshdesk** (`freshdesk-api`): Backup support tool one client evaluated. Read-only.
- **Segment** (`segment-api`): Event pipeline on Nina's stack. Note tracked events so brand microcopy matches reality.
- **Amplitude** (`amplitude-api`): Product analytics on the boutique. Sanity-check that brand changes do not break conversion.
- **PostHog** (`posthog-api`): The brewery's analytics, self-hosted. Read-only.
- **Mixpanel** (`mixpanel-api`): One prospective client evaluated it. Reference only.
- **Google Analytics** (`google-analytics-api`): Standard view for every client site Brandon touches. Monthly skim, not deep dives.
- **Klaviyo** (`klaviyo-api`): Nina's email marketing. Brandon designs templates, never sends.
- **ActiveCampaign** (`activecampaign-api`): The nonprofit's automation. Reference for tone and audience.
- **Mailchimp** (`mailchimp-api`): Patrick Hale's newsletter. Brandon designs the templates, the client sends.
- **Mailgun** (`mailgun-api`): Transactional mail on the brewery's stack.

#### Social, Inspiration & Reference

- **Pinterest** (`pinterest-api`): Client mood boards. One per active brand engagement.
- **LinkedIn** (`linkedin-api`): Hill Design Co. company page, kept quiet. Used for prospect research, not posting.
- **Twitter** (`twitter-api`): Read access to designers Brandon follows. Brandon does not post.
- **Reddit** (`reddit-api`): Lurks r/graphic_design and r/typography for technique threads.
- **YouTube** (`youtube-api`): Morning yoga routines, design tutorials, the occasional product review before a tool purchase.
- **Twitch** (`twitch-api`): Watches one type-design streamer who works on Sundays.
- **TMDB** (`tmdb-api`): Used when Brandon and Piper are picking the next show.
- **Vimeo** (`vimeo-api`): Brand reels for the boutique. Hosted there for embed quality.
- **Spotify** (`spotify-api`): All-day working soundtrack. Wallpaper, not chosen listening.
- **NASA** (`nasa-api`): Image reference for the brewery's "stargazer" seasonal can concept.
- **OpenLibrary** (`openlibrary-api`): Bibliographic lookups for the nonprofit's annual report citations.

#### Local Life, Travel & Errands

- **Uber** (`uber-api`): Friday-night rides home from drinks with Piper. Never drive after a bourbon.
- **DoorDash** (`doordash-api`): Used on flare days when cooking is not happening. Rare.
- **Instacart** (`instacart-api`): Backup grocery option when a deadline week eats Sunday batch-cook.
- **Airbnb** (`airbnb-api`): Drivable weekend trips, cabins in the Gorge or a state park town.
- **Amadeus** (`amadeus-api`): Flight and hotel reference for the back-pocket design pilgrimage trip, kept undated on purpose.
- **Yelp** (`yelp-api`): Vetting new spots in Beckley and Charleston before a client meeting.
- **Google Maps** (`google-maps-api`): Drive times to Fayetteville, trailheads, and client offices. Default for navigation.
- **OpenWeather** (`openweather-api`): Daily check. Damp cold drives fibro flares, so the forecast informs pacing and hiking calls.
- **Zillow** (`zillow-api`): Watching the Beckley market on the slim chance buying eventually beats renting.
- **Ring** (`ring-api`): Doorbell camera at the apartment entrance, shared with the bookstore landlord below.
- **Eventbrite** (`eventbrite-api`): Small WV design and arts meetups Brandon dips into a few times a year.
- **Ticketmaster** (`ticketmaster-api`): One Phoebe Bridgers tour and the Tamarack concert series, that is it.
- **FedEx** (`fedex-api`): Printed brand deliverables and proof shipments to out-of-town clients.
- **UPS** (`ups-api`): Backup courier for the same.
- **Shippo** (`shippo-api`): Label batching when Brandon ships more than two packages at once.

#### Health, Body & Movement

- **MyFitnessPal** (`myfitnesspal-api`): Yoga most mornings and twice-daily walks with Milo. Consistency patterns only, no calorie tracking.
- **Strava** (`strava-api`): Hiking on good days, especially Long Point and Grandview. Private by default.

#### Dev, Ops & Infrastructure (Client Context Only)

- **GitHub** (`github-api`): Read-only access to a Webflow agency's repos when Brandon subcontracts.
- **GitLab** (`gitlab-api`): The brewery's previous web vendor used GitLab. Read access only in case anything was archived there.
- **Sentry** (`sentry-api`): Error monitoring on Nina's boutique. Notify Brandon only on brand-asset 404s, not stack traces.
- **Datadog** (`datadog-api`): One client's infra. Out of scope, read access kept for context.
- **PagerDuty** (`pagerduty-api`): Not on call. Stands by in case a client adds Brandon to a low-priority brand-asset rotation.
- **Okta** (`okta-api`): SSO into the nonprofit's tenant.
- **Cloudflare** (`cloudflare-api`): DNS for Hill Design Co. and a couple of client domains. Touched only when records change.
- **Kubernetes** (`kubernetes-api`): The brewery's commerce stack runs on it. Out of scope. Reference only.
- **ServiceNow** (`servicenow-api`): The nonprofit's IT ticketing. Used once to request a guest account, otherwise quiet.
- **BambooHR** (`bamboohr-api`): One client uses it for headcount data that informs an annual report chart.
- **Greenhouse** (`greenhouse-api`): The same client's hiring brand work occasionally touches Greenhouse job pages.
- **Gusto** (`gusto-api`): A client's onboarding pack pulls brand assets through Gusto for new hires.
- **Coinbase** (`coinbase-api`): One client paid an invoice in stablecoin once. Connection retained, not actively used.
- **Binance** (`binance-api`): Reference only. Brandon does not hold crypto.
- **Kraken** (`kraken-api`): Reference only. Brandon does not hold crypto.
- **Alpaca** (`alpaca-api`): Reference only. Brandon does not trade equities here.
- **Google Classroom** (`google-classroom-api`): Brandon guest-taught a brand identity session for a WVU class in 2025. Read access kept in case the instructor invites them back.

#### Not Connected

- **Notion** (`notion-api`): Hill Design Co. project management lives on Brandon's laptop only. Reference what Brandon describes, never assume project state.
- **Instagram** (`instagram-api`): Brandon's portfolio account `@hilldesign`. Phone only. No posting, no DM access through the assistant.
- Live web search, web browsing, and deep internet research are not available. The agent works only from the connected services listed above and from stored memory.
- United Bank (personal checking, savings, and business checking) and Capital One Venture are phone-only. No balance lookups, no payments.
- Venmo is phone-only. No transactions.
- Jordan Hamrick is never to be contacted without Brandon's explicit, in-the-moment permission.
- Any client's internal systems beyond the access listed above are out of scope by default.
