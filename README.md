# AI for Thought Leaders

Standalone static sales page for **ai4thoughtleaders.com**.

## Run

No installation, build, services, keys or environment variables are required.

```sh
python3 -m http.server 8000
# Open http://localhost:8000
python3 -m unittest discover -s tests -v
```

`index.html` contains the copy and semantic structure. `styles.css` contains the
responsive layout and brand tokens. All images and fonts are local in `assets/`.
There are no trackers, JavaScript dependencies or form submissions.

## Content and design sources

- Copy: Caelan's `AI4TL-1126-salespage.rtf`, supplied 30 November 2026. All supplied
  sentences and both six-item day lists are retained. Line breaks are visual only.
- Design: https://jane-anderson.com.au/piab-2, inspected 30 November 2026.
  Generous white hero, League Spartan Bold headings and Work Sans body typography, full-width
  alternating monochrome sections, square two-column CTAs and editorial grids.
- Header: Caelan's supplied PIAB logo on white, without Jane's masthead or top navigation.
  Jane's photo and the two day-header illustrations are supplied Slack attachments,
  resized/encoded as WebP without content edits. Caelan's photo remains from the reference page.
  Both individual presenter bios are copied verbatim from the live reference (30 November 2026). No PIAB client
  testimonials have been reused as workshop testimonials.
- Font files: Inter and Work Sans, SIL Open Font License, from the supplied brand
  asset library. See `assets/README.md` for source details.

## Review status and publishing

This is a review draft, not a live deployment. Search indexing is intentionally
disabled by the robots meta tag. No Pages workflow, DNS changes, CNAME file or
checkout has been configured. Do not expose the private repository through Pages
until the page and publication are approved.

The primary CTA scrolls to the two date/location columns. There is no enquiry button, registration form or active checkout. Each event column shows the $4,000 + GST full price and $3,000 + GST early-bird price and a disabled placeholder purchase button. Sydney is listed for 22 and 23 May 2027; Gold Coast or Brisbane for 28 and 29 August 2027. Both venues and the August city remain unconfirmed, as in the shared Granola meeting notes.

Dates and locations were added from the shared Granola notes at Caelan's request. The notes do not explicitly repeat the event year; 2027 follows from their upcoming-year context. Venue details, registration and payment URLs are unconfirmed. Caelan specified early-bird deadlines of 1 April 2027 for Sydney and 1 July 2027 for the August event. Full and early-bird prices were added from the same Granola notes at Caelan's request. Confirm them before introducing ticket sales. The supplied manuscript takes priority over earlier meeting notes
where the curriculum differs.

After approval, configure GitHub Pages for the repository and set its custom
domain to `ai4thoughtleaders.com`; configure DNS at the domain provider using
GitHub's current instructions. Confirm HTTPS and both apex/www behaviour before
redirecting any old sales URL. Remove `noindex, nofollow` only for an approved
public launch. GitHub plan eligibility for publishing a private repo has not been
verified.

## Testimonials

Three testimonials supplied by Caelan are included without copy edits (Sue's line break normalised). Keith Abraham and Sue Anderson headshots come from the existing PIAB page; Jessica Schubert's comes from her official Intact Teams About Us page. Exact image source URLs are recorded in `assets/README.md`.
