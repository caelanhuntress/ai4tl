import unittest
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit, unquote

ROOT = Path(__file__).resolve().parents[1]

class Document(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = []
        self.links = []
        self.images = []
        self.headings = []
    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if "id" in attrs:
            self.ids.append(attrs["id"])
        if tag == "a":
            self.links.append(attrs.get("href", ""))
        if tag == "img":
            self.images.append(attrs)
        if tag == "h1":
            self.headings.append(tag)

class SalesPageTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.html = (ROOT / "index.html").read_text()
        cls.doc = Document()
        cls.doc.feed(cls.html)

    def test_landmarks_and_single_heading(self):
        self.assertEqual(len(self.doc.headings), 1)
        self.assertIn('<html lang="en-AU">', self.html)
        self.assertIn('<main id="main" tabindex="-1">', self.html)
        self.assertIn('name="viewport"', self.html)
        self.assertEqual(len(self.doc.ids), len(set(self.doc.ids)))

    def test_links_resolve_and_no_placeholder_links(self):
        for link in self.doc.links:
            self.assertTrue(link)
            self.assertNotEqual(link, "#")
            if link.startswith("#"):
                self.assertIn(link[1:], self.doc.ids)
            else:
                self.assertIn(urlsplit(link).scheme, ("https", "mailto"))

    def test_local_images_exist_and_have_alt(self):
        for image in self.doc.images:
            self.assertTrue(image.get("alt"))
            self.assertTrue((ROOT / image["src"]).is_file())

    def test_all_day_outcomes(self):
        self.assertEqual(self.html.count("<li>"), 12)
        for phrase in (
            "Develop your AI capabilities and confidence.",
            "Create dedicated AI workspaces for your intellectual property.",
            "Capture your authentic writing style with a Voiceprint.",
            "Build a Company Brain that compounds your knowledge.",
            "Create high-quality content without AI slop.",
            "Make your intellectual context portable across AI platforms.",
            "Build a Mission Control dashboard for your practice.",
            "Organise your intellectual property with Pink Sheets and Time Capsules.",
            "Create reusable visual branding instructions.",
            "Configure AI agents to support your workflows.",
            "Establish secure systems for AI delegation.",
            "Explore AI-powered practice management with Practice-in-a-Box 2.0.",
        ):
            self.assertIn(phrase, self.html)

    def test_event_dates_replace_bottom_enquiry(self):
        self.assertIn('id="dates"', self.html)
        self.assertIn('2027-05-22', self.html)
        self.assertIn('2027-05-23', self.html)
        self.assertIn('2027-08-28', self.html)
        self.assertIn('2027-08-29', self.html)
        self.assertIn('Gold Coast or Brisbane', self.html)
        self.assertIn('City and venue to be confirmed.', self.html)
        self.assertNotIn('mailto:', self.html)
        self.assertNotIn('<form', self.html)
        self.assertNotIn('<script', self.html)
        self.assertIn('content="noindex, nofollow"', self.html)

    def test_self_hosted_styles_and_fonts(self):
        css = (ROOT / "styles.css").read_text()
        self.assertNotIn("@import", css)
        self.assertIn("font-family:'League Spartan'", css)
        self.assertTrue((ROOT / "assets/league-spartan-bold.woff2").is_file())
        self.assertIn("grid-template-columns:1fr 1fr", css)
        for name in ("inter-latin.woff", "work-sans-latin.woff"):
            self.assertTrue((ROOT / "assets" / name).is_file())


    def test_requested_header_and_presenter_updates(self):
        self.assertIn('src="assets/piab-logo.png"', self.html)
        header = self.html.split('<header')[1].split('</header>')[0]
        self.assertNotIn('jane-anderson-logo', header)
        self.assertNotIn('<nav', header)
        self.assertIn('assets/jane-talking.webp', self.html)
        self.assertIn('Creator of Practice in a Box', self.html)
        self.assertIn('She leads your practice setup sessions.', self.html)
        self.assertIn('He leads your AI coaching session.', self.html)
        for day in ('one', 'two'):
            self.assertIn(f'assets/day-{day}.webp', self.html)


    def test_testimonials_use_supplied_quotes_and_headshots(self):
        self.assertIn('id="testimonials"', self.html)
        self.assertEqual(self.html.count('<blockquote>'), 3)
        quotes = [{'name': 'Keith Abraham', 'role': 'Professional Speaker', 'slug': 'keith-abraham', 'quote': 'I’ve been a professional speaker for 30 years, always looking for ways to work smarter, not harder. One day in Caelan’s AI program was transformational for my business. I walked away with hands-on skills, tools, and techniques that opened up infinite possibilities for me and my clients. If you’ve ever thought about doing an AI program, this is the one to do.'}, {'name': 'Sue Anderson', 'role': 'High Performance Coach', 'slug': 'sue-anderson', 'quote': 'Absolutely exceeded my expectations, mainly because I just felt safe in the room to ask the question. I can tell you, my creative brain is just exploding. So I do highly recommend it.'}, {'name': 'Jessica Schubert', 'role': 'Executive Coach', 'slug': 'jessica-schubert', 'quote': 'This workshop is specifically for thought leaders, and not for any other type of business in the world. You really understand what we need, for implementing AI in a practice.'}]
        for quote in quotes:
            self.assertIn(quote["quote"], self.html)
            self.assertIn(quote["name"], self.html)
            self.assertIn(quote["role"], self.html)
            self.assertTrue((ROOT / ("assets/" + quote["slug"] + ".webp")).is_file())


    def test_pricing_and_safe_placeholder_purchase_buttons(self):
        self.assertEqual(self.html.count('Full price: $4,000'), 2)
        self.assertEqual(self.html.count('class="early-price">$3,000'), 2)
        self.assertNotIn('Save $1,000 before GST (25%).', self.html)
        self.assertIn("All prices in AUD, excluding GST.", self.html)
        self.assertIn("Early bird - through 1 April 2027", self.html)
        self.assertIn("Early bird - Through 1 July 2027", self.html)
        self.assertNotIn("Early-bird closing dates to be confirmed.", self.html)
        self.assertEqual(self.html.count('type="button" disabled'), 2)
        self.assertEqual(self.html.count('Purchase link coming soon.'), 2)


    def test_presenter_logos_are_in_the_correct_columns(self):
        presenters = self.html.split('id="presenters"')[1].split('</section>')[0]
        jane, caelan = presenters.split('</figure>')[:2]
        self.assertIn('jane-anderson-logo-black.png', jane)
        self.assertNotIn('ai-coaching-academy-logo.png', jane)
        self.assertIn('ai-coaching-academy-logo.png', caelan)
        self.assertNotIn('jane-anderson-logo-black.png', caelan)
        css = (ROOT / "styles.css").read_text()
        self.assertIn(".testimonials{padding:88px 0;background:var(--black);color:var(--white)}", css)
        self.assertIn("background:var(--white);color:var(--black);padding:28px", css)


    def test_presenter_logos_follow_bio_text(self):
        presenters = self.html.split('id="presenters"')[1].split('</section>')[0]
        for column, logo in zip(presenters.split('</figure>')[:2],
                                ('jane-anderson-logo-black.png', 'ai-coaching-academy-logo.png')):
            caption = column.split('<figcaption>')[1].split('</figcaption>')[0]
            self.assertIn(logo, caption)
            self.assertGreater(caption.index('class="presenter-brand"'), caption.rindex('</p>'))
            self.assertNotIn('presenter-brand', column.split('<figcaption>')[0])

    def test_external_footer_links_open_safely_in_new_tabs(self):
        class FooterLinks(HTMLParser):
            def __init__(self):
                super().__init__()
                self.links = []
            def handle_starttag(self, tag, attrs):
                if tag == 'a':
                    self.links.append(dict(attrs))
        footer = FooterLinks()
        footer.feed(self.html.split('<footer>')[1].split('</footer>')[0])
        self.assertEqual(len(footer.links), 3)
        for link in footer.links:
            if link['href'].startswith('https://'):
                self.assertEqual(link.get('target'), '_blank')
                self.assertTrue({'noopener', 'noreferrer'} <= set(link.get('rel', '').split()))
            else:
                self.assertEqual(link['href'], '#main')
                self.assertNotIn('target', link)

if __name__ == "__main__":
    unittest.main()
