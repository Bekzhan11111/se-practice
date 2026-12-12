import unittest
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
SITE = ROOT / "site"

class PortfolioQualityTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.html = (SITE / "index.html").read_text(encoding="utf-8")
        cls.css = (SITE / "styles.css").read_text(encoding="utf-8")
        cls.js = (SITE / "script.js").read_text(encoding="utf-8")

    def test_01_html_document_exists(self):
        self.assertTrue((SITE / "index.html").is_file())

    def test_02_html5_doctype(self):
        self.assertTrue(self.html.lstrip().lower().startswith("<!doctype html>"))

    def test_03_viewport_meta_exists(self):
        self.assertIn('name="viewport"', self.html)

    def test_04_character_encoding_exists(self):
        self.assertIn('charset="utf-8"', self.html)

    def test_05_main_landmark_exists(self):
        self.assertIn("<main", self.html)

    def test_06_navigation_landmark_exists(self):
        self.assertRegex(self.html, r'<nav[^>]*aria-label="Main navigation"')

    def test_07_skip_link_exists(self):
        self.assertIn('class="skip-link"', self.html)

    def test_08_language_selector_has_three_languages(self):
        for lang in ('value="kk"', 'value="ru"', 'value="en"'):
            self.assertIn(lang, self.html)

    def test_09_all_language_dictionaries_exist(self):
        for lang in ("en:", "ru:", "kk:"):
            self.assertIn(lang, self.js)

    def test_10_project_section_exists(self):
        self.assertIn('id="projects"', self.html)

    def test_11_about_section_exists(self):
        self.assertIn('id="about"', self.html)

    def test_12_skills_section_exists(self):
        self.assertIn('id="skills"', self.html)

    def test_13_contact_section_exists(self):
        self.assertIn('id="contact"', self.html)

    def test_14_responsive_tablet_breakpoint_exists(self):
        self.assertRegex(self.css, r"@media\s*\(max-width:\s*900px\)")

    def test_15_responsive_mobile_breakpoint_exists(self):
        self.assertRegex(self.css, r"@media\s*\(max-width:\s*600px\)")

    def test_16_reduced_motion_support_exists(self):
        self.assertIn("prefers-reduced-motion", self.css)

    def test_17_external_contact_details_not_hardcoded(self):
        self.assertNotRegex(self.html.lower(), r"(\+7\d{10}|@gmail\.com|student.?id)")

    def test_18_no_document_upload_or_private_file_links(self):
        self.assertNotRegex(self.html.lower(), r'href=["\'][^"\']+\.(pdf|docx?|xlsx?)')

    def test_19_javascript_is_loaded(self):
        self.assertRegex(self.html, r'<script src="script\.js(\?v=\d+)?"></script>')

    def test_20_css_is_loaded(self):
        self.assertRegex(self.html, r'<link rel="stylesheet" href="styles\.css(\?v=\d+)?">')

    def test_21_theme_toggle_exists(self):
        self.assertIn('id="themeToggle"', self.html)
        self.assertIn('classList.toggle("light")', self.js)

    def test_22_language_change_updates_page_language(self):
        self.assertIn('document.documentElement.lang', self.js)

    def test_23_no_placeholder_lorem_ipsum(self):
        self.assertNotIn("lorem ipsum", self.html.lower())

    def test_24_no_student_id_label_or_value(self):
        self.assertNotIn("student id", self.html.lower())

    def test_25_profile_details_are_present(self):
        self.assertIn("2007", self.html)
        self.assertIn("Information Systems", self.js)
        self.assertIn("Рахманбек Бекжан", self.js)

    def test_26_interests_are_translated(self):
        for key in ("interestFootball", "interestTableTennis", "interestHorseRiding"):
            self.assertIn(key, self.js)

    def test_27_github_contact_link_is_correct(self):
        self.assertIn("https://github.com/Bekzhan11111", self.html)

    def test_28_email_contact_link_is_correct(self):
        self.assertIn("mailto:b_rakhmanbek@kbtu.kz", self.html)

    def test_29_every_i18n_key_exists_in_all_languages(self):
        keys = set(re.findall(r'data-i18n="([^"]+)"', self.html))
        for attrs in re.findall(r'data-i18n-attrs="([^"]+)"', self.html):
            keys |= {pair.split(":")[1] for pair in attrs.split(";")}
        for lang in ("en", "ru", "kk"):
            block = re.search(r"\n  " + lang + r": \{(.*?)\n  \}", self.js, re.S).group(1)
            defined = set(re.findall(r"(\w+):\"", block))
            self.assertEqual(keys - defined, set(), f"missing in {lang}")

    def test_30_language_change_updates_title_and_attributes(self):
        self.assertIn("document.title", self.js)
        self.assertIn("data-i18n-attrs", self.js)

    def test_31_same_font_for_all_languages(self):
        self.assertIn("JetBrains+Mono", self.html)
        self.assertIn("cyrillic-ext", self.html)
        self.assertNotIn("DM Mono", self.css)

if __name__ == "__main__":
    unittest.main(verbosity=2)
