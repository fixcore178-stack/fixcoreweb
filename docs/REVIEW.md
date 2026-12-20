# FixCore Tech preview

[Desktop](preview/home1366.jpg) · [Mobile](preview/home390.jpg) · [Prices](preview/pricing1366.jpg) · [Booking](preview/booking390.jpg)

## What changed

The live site matched fixcoreweb at c99934e. Astro 5 builds static routes through the Cloudflare adapter. Wrangler points to dist and the generated worker. No public customer database was evident in the routes examined. The GitHub connector allowed file reads by path, so this review covers the reachable site and supporting imports. It does not certify every file, CI trigger or Cloudflare setting.

The logo, local headline, theme switch, device artwork, contacts, software booking, service routes, central TT prices and seven-day fitted-part warranty remain. The original pricing title sat behind fixed navigation and the mobile table dropped the model distinction. Customers now see three sample rates on the homepage, model scope on mobile and searchable prices. The home address was already published. Confirm it should remain public before launch. No genuine repair photos or testimonials were listed in site data.

Quotes now ask for part preferences and appointment requests. Prices depend on actual diagnosis and stock. No unsupported price calculation, supplier rates, collection promises or automatic booking. A business enquiry covers existing computer services. No tablet offering was confirmed. Status is by WhatsApp only. Staff must verify the original contact and reference before disclosing details.

## Release checks

Use Node 22 or newer and the repository lock file. Run npm ci then npm run build. Serve dist locally with python -m http.server 8765 --bind 127.0.0.1 -d dist. In another shell install Python Playwright and Chromium and run python tests/journey.py. CHROME optionally selects a local executable. The review environment used npm install with the manifest and the original hosted models and icons, so rerun with the repository lock before release.

17 pages checked at 390 and 1366 px with reduced motion. Local paths resolve, titles clear navigation, pages fit, search and both WhatsApp journeys passed with external requests blocked. Local Chromium load events around 214 and 293 ms are single synthetic samples. The deferred model viewer remains about 1.07 MB before compression. Check real mobile performance, light mode, keyboard and screen reader use, and the Cloudflare preview before release. No live messages sent.

The live homepage and robots file returned 200 and robots allows crawling. This does not establish Google indexing or explain third-party 403s. Check Search Console live inspection and Cloudflare Security Events by request time and Ray ID before changing rules.

Only after explicit approval, review the diff against main, confirm Workers build settings and any connected build triggers, then use the existing production workflow once. If deploying manually, build and run npm run deploy from an authenticated checkout. Check routes, sitemap, domain, contact details and message previews. Roll back to the preceding Workers deployment if needed. Never include the operations database in dist.

## FixCore Operations

Separate local Django prototype for one operator. Use synthetic data until permissions, storage, backups and the release environment have been reviewed. It is not part of the public Worker. From operations on Linux run the following in a private shell.

```sh
umask 077
python3.12 -m venv .venv
. .venv/bin/activate
pip install -r requirements.txt
mkdir -p "$HOME/.local/share/fixcore"
export FIXCORE_DB="$HOME/.local/share/fixcore/desk.sqlite3"
export FIXCORE_SECRET="$(python -c 'import secrets; print(secrets.token_urlsafe(64))')"
python manage.py test
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver 127.0.0.1:8000 --insecure
```

The development static-file flag serves admin CSS on loopback. Never expose this server. Use a stable secret from a secret manager for persistent sessions. Create limited staff groups with Django model permissions. Keep financial records, supplier data, pricing and user management owner-only. Test permissions per role. For any hosted version require a reviewed production server with TLS, secure cookies, trusted hosts, MFA, managed static assets, logging, throttling and encrypted backups.

1. Add suppliers, then import a trusted CSV or XLSX under Parts as owner. Match supplier numeric ID and SKU. Preview and confirm. Export an empty template first. Fields are supplier, sku, name, manufacturer, model, category, quality, image, currency, purchase, weight_g, dimensions_mm, supplier_availability and reorder_at. Map MobileSentrix columns once provided. Never place a raw supplier sheet in public assets.
2. Record purchase orders against demand. For the TT$1,000 starting budget review committed costs manually. Supplier availability never increases stock. Log Receive, Reserve, Use reserved or Release. Log defects as Damage. Use one writer. Concurrent reservations have not been hardened.
3. Record customer, repair, appointments, communications and before/after checks. Enter estimated allocated amounts in TTD apart from the source purchase amount. Review contribution and margin floor. Only the owner can save a quote below the floor with a reason. Public rates remain manually reviewed in src/data/site.ts. No automatic publishing. Select one record for the invoice, receipt or warranty print action. Verify payment totals manually. The invoice shows gross estimate before deposits.
4. Run python report.py for demand, net receipts and estimated contribution. Run python backup.py "$HOME/.local/share/fixcore/backup-$(date +%s).sqlite3" then move a copy to encrypted independent storage. Schedule regular copies and rehearse restore offline with the server stopped and FIXCORE_DB pointing at a separate copy.

Five Django tests passed covering access, CSRF, owner lists, supplier import and export, local stock and pricing. Migrations and a SQLite integrity-checked backup ran on a temporary database. No penetration test or live deployment.

## Remaining integration work

Before self-service tracking, add a dedicated API with a random reference and separate short-lived verification sent to the registered contact. Enforce expiry, attempt limits, uniform errors, per-ticket authorization and no-store responses. Return only status, timestamp, completion window and approved summary. Restrict warranty downloads to completed verified tickets. Never serialize internal records. Test cross-ticket denial and credential expiry. Automated notifications, consent records, supplier-specific mappings, confirmed slot scheduling, integrated invoice reconciliation, production monitoring and scheduled backups remain outstanding.
