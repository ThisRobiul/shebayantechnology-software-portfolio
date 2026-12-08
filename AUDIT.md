# Portfolio audit

**Review date:** 8 December 2026 · Asia/Dhaka

## Product evidence and boundaries

| Study | Public evidence | Scope used in the portfolio |
| --- | --- | --- |
| ERP / POS | [Sample-data demo](https://pos.shebayantechnology.com/) · [public project README](https://github.com/ThisRobiul/shebayan-erp-pos-case-study) | Demo entrance, role selector and documented posting workflow. The repository is the source for reported implementation and prior tests. |
| E-Commerce | [Studio Edit storefront](https://shop.shebayantechnology.com/) · [public project README](https://github.com/ThisRobiul/shebayan-ecommerce-case-study) | Sample-data product catalogue and documented COD workflow. Online gateway and courier integrations are design extensions. |
| Mobile App | [Kahaloo Smart Seba case study](https://github.com/ThisRobiul/kss-case-study) | Related mobile work. This portfolio entry is an offline-first architecture study. |
| Website Development | [Robiul Islam portfolio](https://github.com/ThisRobiul/portfolio) | Related static site reference. The CMS workflow is a design study. |
| LMS | [Tuki Learns source](https://github.com/ThisRobiul/tuki-learns) | Related learning application. The LMS enrollment, assessment and issuance design is a separate proposal. |
| CRM, Booking, Hospital, School, Custom Software, Inventory, Accounting, HR & Payroll, Restaurant | Portfolio brief and synthetic study inputs | Concept / Architecture Study. No product deployment or executed acceptance tests are asserted. |

## Audit scope

The validation targets public-facing documentation, sample contracts, responsive portfolio pages and publication assets. Access policies and tests in proposed systems are acceptance criteria for future product implementation.

## Outstanding external checks

LinkedIn account-specific preview rendering and profile posting require separate access and approval. The artwork and external-link Featured copy are supplied for all entries.

## Local verification

| Check | Result |
| --- | --- |
| Static site structure | 15 pages, one primary heading per page, relative assets and fragment navigation checked. |
| Documentation | Source Markdown relative links validated across all 14 case-study directories and the hub. |
| API examples | 14 request and 14 response fixtures checked against their OpenAPI 3.1 schemas. |
| Diagrams | 87 Mermaid sources parsed in a syntax-only check. Browser sanitization and visual rendering are outside that parser check. Architecture PNG previews were generated with Graphviz. |
| Featured artwork | 15 valid 1200 × 630 PNG covers, 15 distinct manifest destinations and matching cover paths. |
| Evidence | Demo entry points and public project documentation inspected. Product integration and acceptance plans remain separate. |

## Public verification

GitHub Pages built and deployed the portfolio from the hub repository’s `main` branch and `/docs` folder. HTTP requests without account credentials verified the landing page and all 14 direct project routes. Each route returned HTTP 200, pointed to its own canonical URL and returned its assigned 1200 × 630 PNG Open Graph preview. The linked GitHub documentation returned HTTP 200 for all 14 studies.

GitHub publicly hosts 11 case studies in their own repositories. Its new-repository creation limit blocked separate repositories for CRM, Booking and LMS during this release. Their full documentation is published inside the portfolio repository and their GitHub Pages entries are directly shareable. Both existing public demo repositories retain their previous presentation and include the new `engineering-study` directory.

| Public destination | GitHub documentation | Preview |
| --- | --- | --- |
| [Software Engineering Portfolio](https://thisrobiul.github.io/shebayantechnology-software-portfolio/) | [HTTP 200](https://github.com/ThisRobiul/shebayantechnology-software-portfolio) | Open Graph and canonical verified |
| [ERP / POS Management System](https://thisrobiul.github.io/shebayantechnology-software-portfolio/studies/shebayan-erp-pos-case-study/) | [HTTP 200](https://github.com/ThisRobiul/shebayan-erp-pos-case-study) | Open Graph and canonical verified |
| [E-Commerce Platform](https://thisrobiul.github.io/shebayantechnology-software-portfolio/studies/shebayan-ecommerce-case-study/) | [HTTP 200](https://github.com/ThisRobiul/shebayan-ecommerce-case-study) | Open Graph and canonical verified |
| [CRM Software](https://thisrobiul.github.io/shebayantechnology-software-portfolio/studies/shebayan-crm-case-study/) | [HTTP 200](https://github.com/ThisRobiul/shebayantechnology-software-portfolio/tree/main/case-studies/shebayan-crm-case-study) | Open Graph and canonical verified |
| [Booking & Reservation System](https://thisrobiul.github.io/shebayantechnology-software-portfolio/studies/shebayan-booking-case-study/) | [HTTP 200](https://github.com/ThisRobiul/shebayantechnology-software-portfolio/tree/main/case-studies/shebayan-booking-case-study) | Open Graph and canonical verified |
| [Hospital Management System](https://thisrobiul.github.io/shebayantechnology-software-portfolio/studies/shebayan-hospital-management-case-study/) | [HTTP 200](https://github.com/ThisRobiul/shebayan-hospital-management-case-study) | Open Graph and canonical verified |
| [School & Institute Management System](https://thisrobiul.github.io/shebayantechnology-software-portfolio/studies/shebayan-school-management-case-study/) | [HTTP 200](https://github.com/ThisRobiul/shebayan-school-management-case-study) | Open Graph and canonical verified |
| [Website Development Platform](https://thisrobiul.github.io/shebayantechnology-software-portfolio/studies/shebayan-web-platform-case-study/) | [HTTP 200](https://github.com/ThisRobiul/shebayan-web-platform-case-study) | Open Graph and canonical verified |
| [Mobile App Development Framework](https://thisrobiul.github.io/shebayantechnology-software-portfolio/studies/shebayan-mobile-app-case-study/) | [HTTP 200](https://github.com/ThisRobiul/shebayan-mobile-app-case-study) | Open Graph and canonical verified |
| [Custom Software Development Framework](https://thisrobiul.github.io/shebayantechnology-software-portfolio/studies/shebayan-custom-software-case-study/) | [HTTP 200](https://github.com/ThisRobiul/shebayan-custom-software-case-study) | Open Graph and canonical verified |
| [Inventory & Warehouse Management](https://thisrobiul.github.io/shebayantechnology-software-portfolio/studies/shebayan-inventory-case-study/) | [HTTP 200](https://github.com/ThisRobiul/shebayan-inventory-case-study) | Open Graph and canonical verified |
| [Accounting Software](https://thisrobiul.github.io/shebayantechnology-software-portfolio/studies/shebayan-accounting-case-study/) | [HTTP 200](https://github.com/ThisRobiul/shebayan-accounting-case-study) | Open Graph and canonical verified |
| [HR & Payroll Management](https://thisrobiul.github.io/shebayantechnology-software-portfolio/studies/shebayan-hr-payroll-case-study/) | [HTTP 200](https://github.com/ThisRobiul/shebayan-hr-payroll-case-study) | Open Graph and canonical verified |
| [Restaurant Management Software](https://thisrobiul.github.io/shebayantechnology-software-portfolio/studies/shebayan-restaurant-pos-case-study/) | [HTTP 200](https://github.com/ThisRobiul/shebayan-restaurant-pos-case-study) | Open Graph and canonical verified |
| [Learning Management System](https://thisrobiul.github.io/shebayantechnology-software-portfolio/studies/shebayan-lms-case-study/) | [HTTP 200](https://github.com/ThisRobiul/shebayantechnology-software-portfolio/tree/main/case-studies/shebayan-lms-case-study) | Open Graph and canonical verified |

The live landing page was inspected at 1440 px and 390 px. The grid rendered three columns on desktop and one on the phone viewport. Neither width showed horizontal overflow. The Digital Platforms filter reduced the 14 cards to three and All projects restored the full collection. A direct ERP/POS detail route showed the case-study and live-demo links.
