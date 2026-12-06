# WordPress migration audit

Source site: Omar Yussuf (https://wsa-creativecomputing.org/ay2u24)

## Recovered content

- Published pages: 4
- Published posts: 36
- Attachment records: 123
- Navigation records: 10
- Categories: 6 (Algorithmic Thinking & Methods: 7, Applied Programming: 2, Creative Computing (Intro to programming): 12, Creative Industries: 3, Digital Culture: 9, Interactivity and Play: 3)
- Published posts/pages preserve original body HTML and text in `src/data/content.json`.
- Portfolio split: 7 GitHub projects on the Professional Work page; 36 posts grouped under 6 University Work modules.
- Other published records: pmb_design (publish): 9, wp_global_styles (publish): 5, wp_navigation (publish): 1, wp_template (publish): 1. Published plugin/theme records are retained in `otherRecords` but are not visitor-facing pages.
- Private records in WXR: pmb_content: 2, post: 2. Private bodies are excluded from public content data and deployment.

## Media and asset findings

- Supplied image files inventoried: 520 with dimensions, aspect ratio, subject labels, usage suggestions and sampled dominant palette (`asset-library.json`).
- Library composition: repeated light and duotone bitmap UI icon families, creator brand graphics and small animated previews; no local WordPress upload photographs or project media.
- Art direction palette informed by the supplied header: deep navy/black, cool slate, warm near-white and small bright yellow/coral interface accents. UI sprites suit navigation and editorial details; the 272 × 128 header is the brand/hero art; the 660 × 660 file is used as the favicon.
- WordPress attachments referenced: 123; article image references found: 82.
- No original WordPress upload files were present locally. The legacy media host could not be resolved from this environment. Original media URLs remain intact in the content and attachment records; see `src/data/content.json`.

## URL migration

- Page slugs are retained, including the source Contact page slug `year-3`.
- Post paths retain the WXR date and slug (`/YYYY/MM/DD/slug/`); the old WordPress installation prefix `/ay2u24/` is removed on the new root domain.
- Static meta-refresh aliases are generated under `/ay2u24/` on the new host. GitHub Pages cannot redirect the old hostname itself; redirects from the original university domain require support there.

## URL inventory

| Content | Legacy permalink from WXR | New route |
|---|---|---|
| page · Home | https://wsa-creativecomputing.org/ay2u24/ | / |
| page · Projects | https://wsa-creativecomputing.org/ay2u24/projects/ | /projects/ |
| page · Contact Me | https://wsa-creativecomputing.org/ay2u24/year-3/ | /year-3/ |
| page · University Work | https://wsa-creativecomputing.org/ay2u24/university-work/ | /university-work/ |
| post · Generative art | https://wsa-creativecomputing.org/ay2u24/2025/01/01/week-2/ | /2025/01/01/week-2/ |
| post · Digital and Post-Digital Narratives | https://wsa-creativecomputing.org/ay2u24/2025/01/01/week-3/ | /2025/01/01/week-3/ |
| post · Archiving Digital Artefacts | https://wsa-creativecomputing.org/ay2u24/2025/01/01/week-4/ | /2025/01/01/week-4/ |
| post · Digital Spaces | https://wsa-creativecomputing.org/ay2u24/2025/01/01/week-5/ | /2025/01/01/week-5/ |
| post · Interactivity Manifesto | https://wsa-creativecomputing.org/ay2u24/2025/01/01/week-6/ | /2025/01/01/week-6/ |
| post · New Element Of Interface | https://wsa-creativecomputing.org/ay2u24/2025/01/01/week-7/ | /2025/01/01/week-7/ |
| post · A Rule In Gameplay | https://wsa-creativecomputing.org/ay2u24/2025/01/01/week-8/ | /2025/01/01/week-8/ |
| post · Personal A.I Applications | https://wsa-creativecomputing.org/ay2u24/2025/01/01/week-10/ | /2025/01/01/week-10/ |
| post · Bio-Digital Materialization | https://wsa-creativecomputing.org/ay2u24/2025/01/01/week-11/ | /2025/01/01/week-11/ |
| post · Week 1: Data Bending and Digital Art | https://wsa-creativecomputing.org/ay2u24/2025/01/01/week-2-2/ | /2025/01/01/week-2-2/ |
| post · Week 2: Arduino Intro and Ideation | https://wsa-creativecomputing.org/ay2u24/2025/01/01/week-3-2/ | /2025/01/01/week-3-2/ |
| post · Week 3: Raspberry Pi/Twine Game | https://wsa-creativecomputing.org/ay2u24/2025/01/01/week-4-2/ | /2025/01/01/week-4-2/ |
| post · Week 4: Zombie Media Hackathon | https://wsa-creativecomputing.org/ay2u24/2025/01/01/week-5-2/ | /2025/01/01/week-5-2/ |
| post · Week 5: Embodied Sensory Artwork (Leapmotion Theremin) | https://wsa-creativecomputing.org/ay2u24/2025/01/01/week-6-2/ | /2025/01/01/week-6-2/ |
| post · Week 6: Project continuation | https://wsa-creativecomputing.org/ay2u24/2025/01/01/week-7-2/ | /2025/01/01/week-7-2/ |
| post · Week 7: Formative assessment catch up | https://wsa-creativecomputing.org/ay2u24/2025/01/01/week-8-2/ | /2025/01/01/week-8-2/ |
| post · Week 8: Unreal workshop | https://wsa-creativecomputing.org/ay2u24/2025/01/01/week-9-2/ | /2025/01/01/week-9-2/ |
| post · Week 9: Augmentation Aesthetics | https://wsa-creativecomputing.org/ay2u24/2025/01/01/week-10-2/ | /2025/01/01/week-10-2/ |
| post · Week 10: Braccio setup and Cybernetic collaboration | https://wsa-creativecomputing.org/ay2u24/2025/01/01/week-11-2/ | /2025/01/01/week-11-2/ |
| post · Week 11: Bio-Digital convergence | https://wsa-creativecomputing.org/ay2u24/2025/01/01/week-12-2/ | /2025/01/01/week-12-2/ |
| post · Module final assessment: Interactive visualisation with the Arduino Uno | https://wsa-creativecomputing.org/ay2u24/2025/01/13/module-final-assessment-interactive-visualisation-with-the-arduino-uno/ | /2025/01/13/module-final-assessment-interactive-visualisation-with-the-arduino-uno/ |
| post · Project Proposal | https://wsa-creativecomputing.org/ay2u24/2025/02/10/project-proposal/ | /2025/02/10/project-proposal/ |
| post · Proposal Feedback And Planning | https://wsa-creativecomputing.org/ay2u24/2025/02/28/proposal-feedback-and-planning/ | /2025/02/28/proposal-feedback-and-planning/ |
| post · Early Prototypes/Iterations, Peer Reviews And Feedback Analysis | https://wsa-creativecomputing.org/ay2u24/2025/05/20/early-prototypes-iterations-peer-reviews-and-feedback-analysis/ | /2025/05/20/early-prototypes-iterations-peer-reviews-and-feedback-analysis/ |
| post · Weekly Class Activities And Project Relations | https://wsa-creativecomputing.org/ay2u24/2025/02/20/weekly-activities-and-project-relations/ | /2025/02/20/weekly-activities-and-project-relations/ |
| post · Project Promo Presentation and Outcome Documentation Video | https://wsa-creativecomputing.org/ay2u24/2025/05/20/project-presentation-pdf-and-documentation-video/ | /2025/05/20/project-presentation-pdf-and-documentation-video/ |
| post · Final Project Reflection | https://wsa-creativecomputing.org/ay2u24/2025/05/20/final-project-reflection/ | /2025/05/20/final-project-reflection/ |
| post · Learning Journeys | https://wsa-creativecomputing.org/ay2u24/2025/02/14/learning-journeys/ | /2025/02/14/learning-journeys/ |
| post · Weekly readings and task questions | https://wsa-creativecomputing.org/ay2u24/2025/10/25/weekly-submissions/ | /2025/10/25/weekly-submissions/ |
| post · Final Project | https://wsa-creativecomputing.org/ay2u24/2025/10/23/final-project/ | /2025/10/23/final-project/ |
| post · Project Presentation | https://wsa-creativecomputing.org/ay2u24/2026/05/22/project-presentation/ | /2026/05/22/project-presentation/ |
| post · Project Presentation | https://wsa-creativecomputing.org/ay2u24/2026/05/22/project-presentation-2/ | /2026/05/22/project-presentation-2/ |
| post · Project report | https://wsa-creativecomputing.org/ay2u24/2026/05/22/project-report/ | /2026/05/22/project-report/ |
| post · Project report | https://wsa-creativecomputing.org/ay2u24/2026/05/22/project-report-2/ | /2026/05/22/project-report-2/ |
| post · Industry case study | https://wsa-creativecomputing.org/ay2u24/2026/05/22/industry-case-study/ | /2026/05/22/industry-case-study/ |
| post · Module Essay | https://wsa-creativecomputing.org/ay2u24/2026/05/22/module-essay/ | /2026/05/22/module-essay/ |
