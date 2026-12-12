# TSIS #01 — Personal Website

## 1. Project overview

This project is a one-page personal IT portfolio. It introduces my learning interests, developing skills, coursework projects and current goals. The website is an original implementation created for this assignment. It is not a commercial service.

## 2. Requirements

### Functional requirements

| ID | Requirement | Verification |
|---|---|---|
| FR-01 | Show About, Skills, Projects, Goals and Contact sections | Section and navigation checks |
| FR-02 | Support Kazakh, Russian and English | Language selector and translation checks |
| FR-03 | Allow visitors to switch between dark and light themes | Theme toggle check |
| FR-04 | Provide navigation links to page sections | Manual keyboard and click check |
| FR-05 | Show project summaries and learning goals | Content review |

### Non-functional requirements

| ID | Requirement | Verification |
|---|---|---|
| NFR-01 | Responsive layout for desktop and mobile | CSS breakpoints and device checks |
| NFR-02 | Accessible landmarks, labels and skip link | HTML review and keyboard check |
| NFR-03 | No private information | Content/privacy review |
| NFR-04 | No paid hosting, domain or assets required | Deployment configuration review |
| NFR-05 | Readable, maintainable static files | Separate HTML, CSS and JS |

## 3. Content, privacy, ethics and Agile plan

The page contains my name, year of birth (2007), field of study (Information Systems), interests (football, table tennis and horse riding), career goal (analyst), GitHub username and university email address, as I chose to include these profile details. It excludes student ID, home address, phone number, grades, private documents and credentials. I understand that a public email address may receive spam. Project descriptions are framed as learning/coursework work; they do not claim commercial use or production deployment. No other person's information or photograph is included.

The work is organized in small checkpoints: CP1 requirements and scope; CP2 sitemap, wireframes and UML; CP3 first website prototype; CP4 translations, tests and review; CP5 hosting, deployment verification and reflection.The project files are organized by the five required checkpoints. The current Git history contains an initial project commit; the checkpoint history is not presented as a record of earlier work.

## 4. Design and UML

The sitemap and desktop/mobile wireframes are in `design/sitemap.md` and `design/wireframes.md`. Source UML diagrams are `design/use-case.puml` and `design/component.puml`. The design uses a dark technical visual style, high-contrast text, cards, a responsive grid and a small number of accent colors. The layout collapses to one column on mobile.  
### Use Case Diagram

![Use Case Diagram](design/use-case.png)

### Component Diagram

![Component Diagram](design/component.png)

## 5. Vibe-coded implementation

The prototype is in `site/`: `index.html` contains semantic page structure, `styles.css` contains visual styling and responsive rules, and `script.js` contains language and theme interactions. The language selector supports Kazakh, Russian and English. The selected language is stored locally when browser storage is available; the site still works if storage is unavailable. The theme toggle changes the color theme for the current page view.

### Initial AI prompt

> Create an original, responsive, one-page personal portfolio for an IT student. Use plain HTML, CSS and JavaScript without a framework or build step. Include About, profile details, interests, Skills, Projects, Learning Goals and Contact sections; desktop and mobile layouts; accessible navigation; a language selector for Kazakh, Russian and English; and a dark/light theme toggle. Do not invent personal achievements, contact details or sensitive information. Keep the code split into index.html, styles.css and script.js.

### Initial output and human review

The first generated prototype provided the page structure, visual styling and client-side interactions. I reviewed the generated files, adjusted the content to describe coursework accurately, removed unsupported claims and kept personal contact details out of the public page. The implementation and final decisions remain subject to my own review and testing. The actual prompt/output transcript and review notes should be preserved in `ai-evidence.md`.

## 6. Testing, security and quality

The test suite in `tests/test_site.py` contains 31 automated checks for required files, semantic structure, language options, translated dictionaries, section anchors, responsive breakpoints, reduced-motion support, theme controls and privacy-sensitive content patterns.

Run the tests from the repository root:

`py -m unittest discover -s tsis-01/tests -v`

Result: 31 tests passed.

The website was also checked manually. The public HTTPS page opens in Chrome, all three language options work, the mobile layout was checked using browser developer tools, and no red errors appeared in the browser console. A search for prohibited private information patterns in the site files returned no matches.

Static HTML avoids server-side authentication or database attack surfaces. No credentials or private files are included in the website.

## 7. Repository, AI workflow and agentic review

The repository deliverables are kept under `tsis-01/`. Keep AI usage transparent: record prompts, generated output, changes accepted/rejected and human verification in `ai-evidence.md`; summarize tools and responsibility in `AI_USAGE.md`. The independent review checklist is in `evidence/agentic-review.md`. AI suggestions are not treated as proof: tests and manual checks must verify the implementation. Commit each checkpoint using the required `tsis-01: CP<n> ...` format. Keep the pull request open and do not merge it before grading.

## 8. Deployment, launch and reflection

The website was developed as a static website using HTML, CSS and JavaScript. This made it possible to use free hosting without a paid server, database or build service. I selected InfinityFree because it provides free hosting and a subdomain. The website is published at https://bekzhankzz.wuaze.com and opens using HTTPS.

For deployment, I prepared the website files and uploaded the contents of the `site` directory to the hosting web root. After uploading, I opened the public HTTPS address in Chrome. The page loaded successfully without a certificate warning. This confirmed that the website was publicly available.

After deployment, I checked the main website features. The English, Russian and Kazakh language options work, and the page content changes when a different language is selected. I also checked the responsive layout at a smaller screen width. The layout adapts to the smaller screen and the main content remains usable. In the browser Network tab, both the CSS and JavaScript files returned HTTP 200, confirming that these assets loaded successfully. The browser Console was not included in the final verification.

The project helped me understand that website development involves more than writing code. Requirements define the purpose and expected features. A sitemap and wireframes help organize the content before implementation. Separating HTML, CSS and JavaScript made the project easier to understand and maintain. I also learned that responsive design is important because visitors may use different devices and screen sizes.

Multilingual support was an important part of the project. I had to provide the same main information in three languages, including navigation, descriptions and section content. Using separate translation dictionaries made it easier to organize and update the text. I tested the language selector to make sure that it changes the visible content correctly.

Testing was another important stage. Automated tests helped check the website structure, language options, responsive styles and important features. All 31 automated tests passed. However, automated tests cannot fully evaluate visual appearance or translation quality. Manual browser checks are still necessary. I also searched the website files for patterns related to private information and found no matches.

AI assistance helped me organize the project, prepare code and suggest improvements. However, I did not treat generated suggestions as automatically correct. I reviewed the result, ran tests and checked the website manually. This showed me that the developer remains responsible for the final product.

Overall, this project gave me practical experience with the development process: requirements, design, coding, testing, review and deployment. I learned how these stages are connected and why evidence is important. The website is published and its main features have been checked. The instructor-provided validation scripts were not available in the repository, so those checks remain outside the completed verification.
## 9. Launch record

- Hosting: InfinityFree (free tier)
- Public HTTPS URL: https://bekzhankzz.wuaze.com
- Deployment date: 2026-12-12
- HTTPS verified: YES — opened successfully in Chrome without a certificate warning
- Languages: Kazakh, Russian and English — manually checked
- Responsive layout: manually checked at a smaller screen width
- CSS asset: PASSED — HTTP 200 OK
- JavaScript asset: PASSED — HTTP 200 OK
- Browser Console: NOT VERIFIED
- Automated tests: 31 passed
- Instructor checker: PENDING — checker file was not available in the repository
- Submission validator: PENDING — validator file was not available in the repository
- Pull Request: https://github.com/Bekzhan11111/se-practice/pull/2 — OPEN
## 10. Final reflection and limitations

This project is a learning portfolio, not a claim of professional experience. The website has been published using free InfinityFree hosting. Its three language options, responsive layout and main features have been checked. The automated test suite passed all 31 tests, and the CSS and JavaScript assets returned HTTP 200.

Some limitations remain. The browser Console was not verified, and the instructor-provided checker and submission validator were not available in the repository. These checks should be completed if the instructor provides the required scripts. The website should also be updated whenever my skills, projects or learning goals change.

The Pull Request is intentionally left open for instructor review.