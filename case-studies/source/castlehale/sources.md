# Castlehale Press source register

This register accompanies the illustrated case study. Technical references use the author-maintained Castlehale Press repository at revision `f44cb202bb4f8bec6c04093863f9288473ea408d` (November 27, 2026). The five-day build, Johna’s operational independence and distribution milestones are supplied by Sarah Mackenzie Walsh.

The application source is private. References name the implementation without publishing private source files or providing inaccessible repository links.

## S1 — Publishing data model

- `migrations/0001_initial_schema.sql`
- `migrations/0014_reader_commerce.sql`

Symbols: `books`, `editions`, `isbns`, `asin_links`, `author_users`, `rights_records`, `digital_entitlements`.

## S2 — Public catalog projection

- `functions/api/[[path]].ts`

Symbols: `loadPublicCatalog`, `loadCatalog`.

## S3 — Published snapshot read path

- `functions/[[path]].ts`

Symbols: `readPublicSnapshot`, `projectPublicSnapshot`, `normalizedCatalog`.

## S4 — Snapshot publication and build

- `functions/[[path]].ts`
- `scripts/build-public-snapshot.mjs`

Symbols: `publishPublicSnapshot`, `onRequest`.

## S5 — Anonymous client catalog loading

- `src/lib/publishedSnapshot.ts`

Symbols: `loadPublishedSnapshot`.

## S6 — Authoritative edition pricing and checkout

- `functions/lib/stripe-commerce.ts`

Symbols: `loadStripeLines`, `createStripeCheckout`.

## S7 — Payment and tax-handling mode

- `functions/lib/stripe-commerce.ts`
- `README_PAYMENTS.md`

Symbols: `createStripeCheckout`, `processStripeEvent`.

## S8 — Verified payment processing

- `functions/lib/stripe-commerce.ts`

Symbols: `stripeWebhook`, `processStripeEvent`.

## S9 — Checkout dismissal and late payment

- `functions/lib/stripe-commerce.ts`
- `scripts/checkout-lifecycle.test.mjs`

Symbols: `abandonStripeCheckout`, `processStripeEvent`.

## S10 — Reader accounts and private delivery

- `functions/lib/readers.ts`
- `migrations/0014_reader_commerce.sql`

Symbols: `readerForRequest`, `createReaderSession`, `handleReaders`.

## S11 — Hosted paperback fulfillment

- `functions/lib/lulu-direct.ts`
- `README_PAYMENTS.md`

Symbols: `luluButtonId`, `saveLuluProduct`.

## S12 — Report preview and reconciliation

- `functions/api/[[path]].ts`
- `migrations/0001_initial_schema.sql`
- `README_IMPORTS.md`

Symbols: `handleAdmin`, `normalizeSalesRow`, `matchBookId`, `sales_imports`, `sales_rows`.

## S13 — Author assignments and permissions

- `functions/api/[[path]].ts`
- `README_AUTHOR_PORTAL.md`
- `scripts/portal-auth.test.mjs`

Symbols: `authorScopeSql`, `packageScopeSql`, `accessibleBook`, `getFinancialAuthorIds`, `loadPlatformWorkspace`.

## S14 — Publication packages and channel work

- `functions/api/[[path]].ts`
- `migrations/0004_platform_operating_system.sql`

Symbols: `createPublicationPackage`, `registerPublicationFile`, `publication_jobs`.

## S15 — Rights presentation and international discovery

- `src/components/RightsCatalogPage.tsx`
- `shared/rights-taxonomy.ts`
- `shared/locales.ts`
- `functions/[[path]].ts`

Symbols: `RightsCatalogPage`, `PropertyDossier`, `localizedCatalog`, `seoHead`, `sitemapEntries`.

## S16 — Five-day build sprint and product outcome

Sarah Mackenzie Walsh designed and built the Castlehale Press publishing platform in five days for her mother, Johna Walsh, to operate herself at 77. Johna wrote six Western novels in two trilogies. Publishing difficulties prompted the build. The novels entered distribution through IngramSpark, Draft2Digital and Amazon Kindle Direct Publishing alongside direct channels.


## S17 — Approved artwork and asset revisions

- `README.md`
- `scripts/check-static-covers.mjs`
- `functions/api/[[path]].ts`

Symbols: `uploadScopedBookAsset`.

## S18 — Provider identity, invitations and publisher sessions

- `functions/api/[[path]].ts`
- `functions/lib/reader-redirects.ts`
- `scripts/portal-auth.test.mjs`

Symbols: `startOAuth`, `finishOAuth`, `fetchProviderProfile`, `fetchGoogleProfile`, `verifyJwt`, `upsertOAuthUser`, `createSession`, `currentUser`, `hashSessionToken`, `matchesOAuthBrowser`.

## S19 — Author and administrative management

- `functions/api/[[path]].ts`
- `scripts/portal-auth.test.mjs`
- `README_AUTHOR_PORTAL.md`

Symbols: `adminEditorEntities`, `handleAdmin`, `handleAuthor`, `loadAdminEditor`, `createAdminEditorRecord`, `updateAdminEditorRecord`, `changesOwnerAccount`, `updateScopedAuthor`, `updateScopedBook`, `createScopedEdition`, `createScopedIsbn`, `audit`.
