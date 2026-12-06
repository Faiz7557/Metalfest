# Skillpack Claude Code — 2026-12-05

Kumpulan seluruh skill yang terinstal di `~/.claude/skills` (134 skill, 2321 file),
plus daftar plugin marketplace beserta perintah instalnya.

## Isi

```
skillpack/
├── README.md        ← file ini
├── install.ps1      ← salin semua skill ke ~/.claude/skills (Windows)
├── install.sh       ← sama, untuk macOS/Linux/Git Bash
└── skills/<nama>/   ← satu folder per skill (SKILL.md + aset)
```

Yang **tidak** ikut:
- `node_modules/`, `__pycache__/`, `.git/` — jalankan ulang `npm install` di folder skill yang membutuhkannya (mis. `design-dna/scripts`).
- `synced/` — skill bawaan Anthropic yang disinkronkan otomatis oleh aplikasi.
- Plugin marketplace — besar dan bisa diinstal ulang; lihat bagian **Plugin**.

Skill yang berupa symlink (dari `~/.agents/skills`) sudah di-*dereference*: yang dibundel adalah file aslinya.

## Instalasi

Ekstrak zip, lalu dari folder `skillpack/`:

```powershell
powershell -ExecutionPolicy Bypass -File .\install.ps1
```

```bash
bash install.sh
```

Skill dengan nama yang sudah ada **tidak ditimpa** (dilewati). Hapus dulu foldernya jika ingin memperbarui.
Restart Claude Code setelah instalasi.

## Daftar skill (134)

| Skill | Deskripsi |
|---|---|
| `3-statement-model` | Complete, populate and fill out 3-statement financial model templates (Income Statement, Balance Sheet, Cash Flow Statement) . Use when asked to fill out model templates, complete … |
| `accessibility-review` | Audits a selected Figma frame, component, or set against WCAG 2.2 AA. Computes real contrast ratios, tap-target sizes, and label/color checks — never eyeballed — then pins one cons… |
| `aeon` | This skill should be used for time series machine learning tasks including classification, regression, clustering, forecasting, anomaly detection, segmentation, and similarity sear… |
| `afk` | Works through a project while you're away, finding improvements and new ideas, building the best of them on a local branch and leaving a report for when you're back. |
| `ai-paraphrase` | Audit a text for signs of AI-generated writing, then rewrite it to read as human. Use when the user says things like "revisi ini biar ga keliatan AI", "bikin ini ga kayak ChatGPT",… |
| `animate` | Build an animation from scratch, making the decisions in the order that determines whether it feels right — should it animate at all, what purpose, which tool, which properties, wh… |
| `animate-expo` | Build animations in React Native and Expo, making the decisions in the order that determines whether they feel right — should it animate, which thread it runs on, which properties,… |
| `animation-performance` | Keep web animations inside the frame budget — animate composite-only properties, keep motion off the main thread when the page is busy, and find the cause when an animation drops f… |
| `animation-vocabulary` | Reverse-lookup glossary that turns a vague description of a web animation or motion effect into its exact term ("the bouncy thing when a popover opens" → Pop in; "the iOS rubber-ba… |
| `apple-design` | Apple's approach to interface design and fluid, physical motion, translated for the web. Use when building or reviewing gesture-driven UI, spring animations, drag/swipe/sheet inter… |
| `archify` | Create polished, validated architecture, workflow, sequence, data-flow, and lifecycle/state diagrams as explorable standalone HTML with inline SVG, dark/light themes, optional trac… |
| `ask-emil` | Ask which skill or flow fits your situation. A router over the skills in this repo. |
| `ask-sonner` | Guide to Sonner, the React toast library — install and wire up the Toaster, pick the right toast() call, promise and loading toasts, updating, dismissing and persisting toasts, sty… |
| `audit-xls` | Audit a spreadsheet for formula accuracy, errors, and common mistakes. Scopes to a selected range, a single sheet, or the entire model (including financial-model integrity checks l… |
| `baseline-ui` | Quickly deslop UI code by fixing spacing, hierarchy, typography, and small layout issues. Use when the interface needs a fast cleanup or polish pass. |
| `bento-board-ui` | Turns brand assets or an existing design (logo, colors, photos, landing page) into a polished bento-style brand presentation board — the kind you see on Dribbble and Behance. Use w… |
| `better-accessibility` | Reviews and fixes keyboard and focus behavior, ARIA, accessible names, forms, screen-reader announcements, motion and zoom against WCAG 2.2. |
| `better-colors` | Builds and checks color systems by generating palettes, naming semantic tokens, converting between formats and measuring contrast. |
| `better-interface` | Reviews a screen, flow or whole interface across accessibility, layout, writing, typography, color, UI polish and motion, and returns one ranked report. |
| `better-layout` | Sets grouping, alignment, reading order, responsive structure and room for translated text, so a layout holds up when it is resized, translated or mirrored. |
| `better-typography` | Sets and reviews how text renders, from the type scale and spacing to font features, wrapping, truncation and punctuation. |
| `better-ui` | Polishes surfaces and icons with exact values for border radius, optical alignment, shadows and icon states. |
| `better-writing` | Writes and reviews interface copy, from labels and errors to empty states and confirmations, so it matches the product's voice and tells people what to do next. |
| `break` | Renders a component you choose under every scenario that can reach it on a temporary page and stress tests it. |
| `break-ui` | Try to break a piece of UI by feeding it worst-case data — long names, unbreakable emails, one-letter names, missing fields, huge counts, zero items, long labels, non-Latin text, e… |
| `build-design` | Builds UI from a Figma file or a design image so it matches the design, using the project's existing tokens and components. |
| `business-model` | Generate a Business Model Canvas with all 9 building blocks. Use when creating a business model, documenting how a business creates value, or analyzing an existing business model. |
| `choreograph` | Coordinate several elements that animate together — decide what moves, in what order, how much they overlap, and what stays still — so a group reads as one intentional motion inste… |
| `citation-management` | Comprehensive citation management for academic research. Search OpenAlex, PubMed, and Google Scholar for papers, extract accurate metadata, validate citations, and generate properl… |
| `claudex-loop` | Harden a plan with independent Claude/Codex review, then optionally build and cross-inspect it. Start in either Claude Code or Codex: the host plans and the other provider reviews.… |
| `claudex-route` | Recommend a model and a scoped handoff for a task in Claude Code or Codex. Use when choosing who should handle a task, seeking a second opinion, getting unstuck, or delegating focu… |
| `codex-build` | Have Codex implement a concrete work order and have Claude independently inspect the final changes. Preserves the explicit Codex builder choice; use claudex-loop for host-based pla… |
| `codex-review` | Have Codex independently review an existing implementation plan while Claude coordinates a bounded revision loop. For automatic reviewer selection from either host, use claudex-loo… |
| `commodities` | Analyze commodity markets including futures curve dynamics, roll yield, and supply/demand fundamentals. Use when the user asks about commodity investing, commodity ETFs, contango, … |
| `component-canvas` | Build a full-screen, interactive canvas to explore existing UI components and their variants with pan and zoom. |
| `convert-documents-to-markdown` | Convert Word (.doc, .docx), PowerPoint (.ppt, .pptx), Excel (.xls, .xlsx), OpenDocument (.odt, .ods, .odp), RTF, EPUB, CSV, and PDF files to GitHub-Flavored Markdown. Use when a ta… |
| `court` | Put an idea on trial in front of a jury of 12 Claudes. A prosecutor Claude argues it fails, a defense Claude argues it works, they rebut each other, 12 juror Claudes with different… |
| `create-canvas` | Build a freeform canvas to explore, compare, and iterate on anything. |
| `create-design-md` | Create or update a DESIGN.md from an existing product repository or public website. Use when asked to document an interface's design language, reconstruct its visual system, extrac… |
| `dcf-model` | Real DCF (Discounted Cash Flow) model creation for equity valuation. Retrieves financial data from SEC filings and analyst reports, builds comprehensive cash flow projections with … |
| `design-dna` | Extract, define, and apply design DNA across three dimensions: design system (tokens), design style (qualitative feel), and visual effects (Canvas, WebGL, 3D, particles, shaders, s… |
| `diagram-design` | Create branded architecture, architecture delta, IT current-state, flowchart, sequence, state machine, ER/data model, steps, timeline, git graph, swimlane, quadrant, radar/spider, … |
| `dig-deeper` | Turn a prompt or task into a deeper version of itself (not a bigger one): diagnose what a top professional in that field would do differently (the work they'd add, the raw material… |
| `dimensional-analysis` | Audits code for unit and decimal-scaling bugs and annotates it with dimensional comments recording the units of each value. Use when someone asks to audit or review code for unit c… |
| `embedded-captions` | Add captions or subtitles to an existing single-subject talking-head video without editing the footage. Use for plain verbatim captions, cinematic captions embedded behind the subj… |
| `emil-design-eng` | Emil Kowalski's design-engineering philosophy for UI polish, component design, animation decisions, and the invisible details that make software feel great. Use when building or re… |
| `engineering-calc-report` | Turns engineering calculations, scripts, or notes into a formal, checkable calculation report — objective, inputs with sources, assumptions, method with equations, unit-checked res… |
| `excalidraw-skill` | Excalidraw canvas toolkit for creating, editing, and refining diagrams on a live canvas. Use when an agent needs to (1) draw or lay out diagrams, (2) iteratively refine them by des… |
| `experimental-design` | Designs experiments and studies BEFORE data is collected — choosing a design, randomizing, blocking, and laying out treatment combinations so results are interpretable. Use wheneve… |
| `explain-interface` | Explains how a website, a visual effect or an animation was built, from a live URL or a screenshot. |
| `exploratory-data-analysis` | Performs bounded, local exploratory analysis of explicitly supported scientific files. Supports redacted CSV/TSV/JSON profiles; optional NumPy, HDF5, FASTA/FASTQ, and basic image m… |
| `faceless-explainer` | Turn arbitrary text — an article, notes, a topic, a brief — into a faceless explainer video: there is no site or footage to capture, so the visuals are invented per scene (typograp… |
| `figma` | Bring Figma into a HyperFrames video - rendered assets, brand tokens, components, storyboard frames as reconstructed motion (frames read as states, not slides), shaders and connect… |
| `find-animation-opportunities` | Search a codebase or UI for places that don't animate but should, and reject everything that shouldn't. Read-only; it proposes motion with exact values, it does not implement it. U… |
| `find-skills` | Helps users discover and install agent skills when they ask questions like "how do I do X", "find a skill for X", "is there a skill that can...", or express interest in extending c… |
| `fixing-accessibility` | Audit and fix HTML accessibility issues including ARIA labels, keyboard navigation, focus management, color contrast, and form errors. Use when adding interactive controls, forms, … |
| `fixing-metadata` | Audit and fix HTML metadata including page titles, meta descriptions, canonical URLs, Open Graph tags, Twitter cards, favicons, JSON-LD structured data, and robots directives. Use … |
| `fixing-motion-performance` | Audit and fix animation performance issues including layout thrashing, compositor properties, scroll-linked motion, and blur effects. Use when animations stutter, transitions jank,… |
| `gdoc-output` | Add-on untuk /great-paper: menambah versi DOCX yang aman diupload ke Google Drive dan dibuka sebagai Google Docs, dengan rumus tetap editable dan tampilan sedekat mungkin dengan PD… |
| `gemini-loop` | Cross-check work between Claude Code and Gemini (the model family behind Antigravity) through the headless Gemini CLI: Gemini reviews a plan, optionally builds it, and the provider… |
| `general-video` | Author or edit a custom HyperFrames composition when no specialized workflow fits, or when BRIEF.md sets flow: companion. Use for longer or multi-scene pieces, brand and sizzle ree… |
| `gestures` | Build drag, swipe, and sheet interactions that track the finger 1:1 and stay interruptible. Use when building or fixing anything the user drags, swipes, flings, holds, or dismisses… |
| `graphify` | Use for any question about a codebase, its architecture, file relationships, or project content — especially when graphify-out/ exists, where the question should be treated as a gr… |
| `great-paper` | Bikin atau edit paper (esai, karya tulis, paper lomba, laporan) dengan struktur project yang bisa di-regenerate: folder /paper berisi /output (PDF + DOCX) dan /script (generator), … |
| `hyperframes` | Read first to make, edit, animate or render any video with HyperFrames (HTML rendered to video), including launch films, explainers, music videos, charts, maps, vertical clips, tit… |
| `hyperframes-animation` | All animation knowledge for HyperFrames — atomic motion rules, multi-phase scene blueprints, scene transitions, broader motion-design techniques, AND the seven runtime adapters (GS… |
| `hyperframes-audio` | Use when audio already placed in a HyperFrames composition needs to be mixed: fade-in/fade-out, crossfade, track gain or volume, volume automation, ducking, a music bed that fights… |
| `hyperframes-cli` | HyperFrames CLI - scaffold, check frames, edit timelines, preview, render, share and project history; read JSON and recover from failures. |
| `hyperframes-core` | The HyperFrames composition contract — build one renderable project. Use for composition structure, the `data-*` timing attributes, `class="clip"`, tracks, sub-compositions, variab… |
| `hyperframes-creative` | Non-animation creative direction for HyperFrames videos. Use for design spec (frame.md / design.md) handling, palettes, typography, narration, beat planning, audio-reactive visuals… |
| `hyperframes-keyframes` | Use when a HyperFrames composition needs a punch-in, punch-out, zoom, reframe, Ken Burns treatment, camera move, visual match/whip handoff, or other seek-safe 2D/3D keyframes; also… |
| `hyperframes-registry` | About 450 ready-made HyperFrames blocks and components installed as editable source - transitions, overlays, titles, kinetic type, captions, charts, map overlays, 3D, camera moves.… |
| `hyperframes-studio` | Use when working with a person on a HyperFrames project in Studio: first, whether their message asks for a change at all (questions, loose ideas and "don't change anything" get an … |
| `improve-animations` | Survey a codebase's animation and motion code as a senior motion advisor, then produce a prioritized audit and self-contained implementation plans for other agents (or cheaper mode… |
| `improve-ui` | Audit an existing product surface against its own design evidence, identify verified UI problems, and write self-contained implementation plans for another agent. Strictly read-onl… |
| `interface-review` | Reviews a branch, pull request or uncommitted change for the interface problems it introduced or regressed, across accessibility, layout, writing, typography, color, UI and motion. |
| `lean-canvas` | Generate a Lean Canvas with problem, solution, metrics, cost structure, UVP, unfair advantage, channels, segments, and revenue. Use when exploring a lean startup canvas, testing a … |
| `learn-taste` | Turn a session's design corrections into rules, with their why, in DESIGN.md, a project skill, or a lint check. |
| `linkedin-ghostwriting` | B2B LinkedIn ghostwriting — hooks, post structures, and copywriting frameworks for conversion-focused posts. Use when the user wants to write LinkedIn content, create ghostwritten … |
| `linkedin-profile-optimizer` | Optimize LinkedIn profile for searchability, recruiter visibility, and engagement |
| `literature-review` | Conducts systematic, scoping, and narrative literature reviews using PubMed, arXiv, bioRxiv, Semantic Scholar, and other appropriate sources. Use for research synthesis, reproducib… |
| `market-sizing-analysis` | Calculate TAM/SAM/SOM for market opportunities using top-down, bottom-up, and value theory methodologies. Use this skill when sizing markets, estimating addressable revenue, valida… |
| `matplotlib` | Creates and customizes scientific plots with Matplotlib. Used for fine-grained control over plot elements, novel plot types, and scientific workflows. Export to PNG/PDF/SVG for pub… |
| `media-use` | Get or make any media for a HyperFrames video - music, sound effects, images, icons, logos, voiceover, avatar and generated video, transcripts, cutouts, colour grades and looks - w… |
| `mobile-native` | Make a web app feel native on a phone — the small CSS and meta-tag fixes that separate "a website in a browser" from something that feels installed. Covers sticky hover states, tap… |
| `motion-design` | Applies motion design principles to create emotionally-driven, technically sound animations and transitions. Provides timing, easing, choreography, and Disney animation principles … |
| `motion-graphics` | Use when creating a short, design-led motion graphic where motion is the message — kinetic typography, stat count-up, chart/data-viz hit, logo sting / brand lockup, lower-third / c… |
| `music-to-video` | Turn a music track (an audio file, a video to pull audio from, or a track generated from a mood brief) into a beat-synced video — lyric video, slideshow, or kinetic promo. The musi… |
| `paper-lookup` | Searches 18 scholarly APIs for papers, preprints, citations, open-access full text, repository records, and journal OA status, and returns results with reproducible provenance. Cov… |
| `peer-review` | Prepares evidence-bounded, constructive peer-review drafts and structured manuscript assessments. Supports authorized review of scientific manuscripts, protocols, preprints, or res… |
| `pestle-analysis` | Perform a PESTLE analysis covering Political, Economic, Social, Technological, Legal, and Environmental factors. Use when assessing the macro environment, doing strategic planning,… |
| `pexels` | Cari dan download foto & video stock gratis dari Pexels (b-roll, footage, gambar, background). Pakai kalau user minta stock footage, b-roll, klip pendek, gambar stok, atau bahan vi… |
| `pfmea-process` | Build a PFMEA worksheet, process risk analysis, or AP table using the AIAG-VDA FMEA Handbook 2019 7-step approach. Covers Structure Analysis, Function Analysis, Failure Analysis, R… |
| `pick-ui-library` | Pick the library for a frontend task from a curated list — primitives, toasts, drawers, command menus, OTP, numbers, charts, virtualization, drag and drop, state, styling. |
| `playwright-cli` | Automate browser interactions, test web pages and work with Playwright tests. |
| `polars` | High-performance DataFrame library for Python ETL, analytics, and pandas migration. It supports expression-based data manipulation with lazy query optimization, parallel execution,… |
| `pr-to-video` | Turn a GitHub pull request (a PR URL, owner/repo#N, or 'this PR' in a checked-out repo) into a code-change explainer video — changelog, feature reveal, fix, or refactor walkthrough… |
| `pricing-strategy` | Analyze and design pricing strategies including pricing models, competitive pricing analysis, willingness-to-pay estimation, and price elasticity. Use when setting prices, evaluati… |
| `prototype` | Build multiple genuinely different versions of a UI piece you describe, rendered behind a visual picker so you can flip through them live and promote the one that feels right. |
| `pycalphad` | Computes finite-temperature CALPHAD equilibria, phase fractions, and phase compositions from thermodynamic TDB databases using pycalphad. Use for alloy phase stability, equilibrium… |
| `pymatgen` | Analyzes, validates, converts, and transforms materials structures and computed materials data with pymatgen. Use for local phase diagrams, symmetry sensitivity, electronic-structu… |
| `pytorch-lightning` | Deep learning framework (PyTorch Lightning / lightning package). Organize PyTorch code into LightningModules, configure Trainers for multi-GPU/TPU, implement data pipelines, callba… |
| `remotion-to-hyperframes` | Bring existing video code or footage into HyperFrames and verify it frame by frame against the original - Remotion first, also Motion Canvas, Lottie, Three.js, p5.js, canvas or pla… |
| `remove-animations` | Find the animations an interface doesn't need and remove them — motion on keyboard actions, high-frequency surfaces, functional data, and decoration with no purpose — then clean up… |
| `research-paper-writing` | Improve academic paper writing quality for ML/CV/NLP-style papers with clear section structure, paragraph flow, and reviewer-facing presentation. Use when drafting or revising Abst… |
| `reverse-any-video` | Rebuild any video file as an editable HyperFrames project - motion graphics, talking heads, live action or AI-generated footage - checked against the original frame by frame. Use t… |
| `review-animations` | Reviews animation and motion code against a high craft bar derived from Emil Kowalski's design engineering philosophy. Default to flagging; approval is earned. |
| `saas-animation` | Make short, high-end SaaS, app, product and brand animations (about 8–20s) with Claude, built as code and rendered to 4K video, without any AI video or image generator. Always star… |
| `scientific-critical-thinking` | Evaluates scientific claims and evidence quality. Applies to experimental design validity, biases and confounders, statistical interpretation, evidence grading frameworks (GRADE, C… |
| `scientific-schematics` | Generates scientific diagram drafts using Nano Banana 2 AI with smart iterative refinement. Uses Gemini 3.7 Flash for quality review. Refines when the review requests improvement, … |
| `scientific-visualization` | Creates and audits truthful, accessible, publication-ready scientific figures with Matplotlib, Seaborn, or Plotly. Use it for figure design, multi-panel layouts, uncertainty and mi… |
| `scientific-writing` | Drafts, revises, and audits scientific manuscripts or reports with explicit evidence provenance, reporting-guideline coverage, authorship accountability, confidentiality controls, … |
| `scikit-learn` | Supports machine learning in Python with scikit-learn. Applies when working with supervised learning (classification, regression), unsupervised learning (clustering, dimensionality… |
| `scroll-craft` | Build premium scroll-driven landing pages for service, product, food, and drink brands. Plan the visitor journey, page grammar, emotional peak, and bespoke signature move. Create d… |
| `shap` | Explain and audit machine-learning predictions with SHAP. Use for selecting SHAP explainers and maskers, computing and validating feature attributions, handling multi-output explan… |
| `shark` | Pitch your business idea to a Shark Tank-style panel of 5 Claude sharks who only want to say no. Each investor grills it with their three hardest questions, a founder Claude answer… |
| `slideshow` | Build a HyperFrames slideshow to present live - slides, fragment reveals, branching hotspots and presenter mode with speaker notes, served by `hyperframes present` - or turn an exi… |
| `startup-financial-modeling` | Build comprehensive 3-5 year financial models with revenue projections, cost structures, cash flow analysis, and scenario planning for early-stage startups. Use this skill when cre… |
| `state-machine` | Renders every state of a component you choose on a throwaway page, with mock data and a switcher, so you can work on each state. |
| `statistical-analysis` | Guided statistical analysis for research data - test selection, assumption checking, effect sizes, power analysis, Bayesian alternatives, and APA-formatted reporting. Use whenever … |
| `style-sampling` | Make a new episode in a proven video style - Collage Explainer, Finance Explainer, Animated Science Explainer, 3D Brand Explainer, 3D True Crime - on the person's topic. Use for "a… |
| `supabase` | Use when doing ANY task involving Supabase. Triggers: Supabase products (Database, Auth, Edge Functions, Realtime, Storage, Vectors, Cron, Queues); client libraries and SSR integra… |
| `supabase-postgres-best-practices` | Postgres best practices maintained by Supabase, for Postgres running anywhere. Load this skill BEFORE writing or changing anything that lives in a Postgres database: creating or al… |
| `sympy` | Performs exact symbolic mathematics with SymPy for algebra, calculus, equation solving, symbolic linear algebra, physics, and lambdify or LaTeX code generation. Use when a task nee… |
| `talking-head-recut` | Package an existing talking-head / interview / podcast video with timed, designed GRAPHIC OVERLAY cards — kinetic titles, lower-thirds, data callouts, quotes, side panels, picture-… |
| `timesfm-forecasting` | Performs zero-shot time-series forecasting with Google's TimesFM, including regular-grid CSV preparation, quantile forecasts, XReg covariates, and held-out evaluation. Uses the Apa… |
| `transformers` | Hugging Face Transformers for loading Hub models, running pipeline inference, text generation, and Trainer fine-tuning on NLP, vision, audio, and multimodal tasks. Applies when wor… |
| `ui-skills-root` | Use before UI-related work to select the smallest useful UI Skills context through the ui-skills CLI. |
| `uncertainty-and-units` | Tracks physical units and propagates measurement uncertainty in scientific calculations using pint and uncertainties. Use for unit conversion and dimensional checking, GUM uncertai… |
| `unit-economics` | Analyze unit economics for PE targets — ARR cohorts, LTV/CAC, net retention, payback periods, revenue quality, and margin waterfall. Essential for software/SaaS, recurring revenue,… |
| `value-proposition` | Design a detailed value proposition using a 6-part JTBD template — Who, Why, What before, How, What after, Alternatives. Use when creating a value proposition, analyzing customer v… |
| `variant` | Builds multiple variants of a component you're working on and helps you iterate and pick one. |
| `write-swift` | How to write modern Swift well — modeling with value types, Swift 6 data-race safety and approachable concurrency (@concurrent, main-actor-by-default, actors, task groups), protoco… |
| `youtube-transcript` | Get a timestamped transcript from a YouTube (or Vimeo, TikTok, Twitter, Twitch, podcast) URL — word-level or cue-level, as JSON, SRT, or plain text. Use whenever the user pastes a … |

## Plugin (22)

| Plugin | Marketplace |
|---|---|
| `academic-research-skills` | `academic-research-skills` |
| `agent-skills` | `addy-agent-skills` |
| `andrej-karpathy-skills` | `karpathy-skills` |
| `autoresearch` | `autoresearch` |
| `cache-keeper` | `nateherk-mods` |
| `caveman` | `caveman` |
| `claude-code-setup` | `claude-plugins-official` |
| `claude-security` | `claude-plugins-official` |
| `document-skills` | `anthropic-agent-skills` |
| `ecc` | `ecc` |
| `example-skills` | `anthropic-agent-skills` |
| `figma` | `claude-plugins-official` |
| `icons8` | `icons8` |
| `magnific` | `magnific` |
| `nvidia-kaggle` | `nvidia-kaggle` |
| `openseo` | `openseo` |
| `ponytail` | `ponytail` |
| `probabl-skills` | `probabl-skills` |
| `statusbar` | `faiz-mods` |
| `superpowers` | `claude-plugins-official` |
| `token-weather-usage` | `augiefra-mods` |
| `understand-anything` | `understand-anything` |

Pasang ulang di Claude Code (ketik satu per satu). Tambah marketplace dulu:

```
/plugin marketplace add Imbad0202/academic-research-skills
/plugin marketplace add https://github.com/addyosmani/agent-skills.git
/plugin marketplace add anthropics/skills
/plugin marketplace add uditgoenka/autoresearch
/plugin marketplace add JuliusBrussee/caveman
/plugin marketplace add anthropics/claude-plugins-official
/plugin marketplace add https://github.com/affaan-m/ECC.git
/plugin marketplace add icons8/agent-skills
/plugin marketplace add multica-ai/andrej-karpathy-skills
/plugin marketplace add freepik-company/magnific-plugin
/plugin marketplace add https://github.com/NVIDIA/nvidia-kaggle.git
/plugin marketplace add every-app/open-seo
/plugin marketplace add DietrichGebert/ponytail
/plugin marketplace add probabl-ai/skills
/plugin marketplace add Egonex-AI/Understand-Anything
```

Lalu instal plugin:

```
/plugin install academic-research-skills@academic-research-skills
/plugin install agent-skills@addy-agent-skills
/plugin install andrej-karpathy-skills@karpathy-skills
/plugin install autoresearch@autoresearch
/plugin install cache-keeper@nateherk-mods
/plugin install caveman@caveman
/plugin install claude-code-setup@claude-plugins-official
/plugin install claude-security@claude-plugins-official
/plugin install document-skills@anthropic-agent-skills
/plugin install ecc@ecc
/plugin install example-skills@anthropic-agent-skills
/plugin install figma@claude-plugins-official
/plugin install icons8@icons8
/plugin install magnific@magnific
/plugin install nvidia-kaggle@nvidia-kaggle
/plugin install openseo@openseo
/plugin install ponytail@ponytail
/plugin install probabl-skills@probabl-skills
/plugin install statusbar@faiz-mods
/plugin install superpowers@claude-plugins-official
/plugin install token-weather-usage@augiefra-mods
/plugin install understand-anything@understand-anything
```

Marketplace lokal (salin manual foldernya dari mesin asal, lalu `/plugin marketplace add <path>`):
- `augiefra-mods` → `C:\Users\Faiz Iqbal\.claude\augiefra-mods` (folder lokal, tidak portabel)
- `faiz-mods` → `C:\Users\Faiz Iqbal\.claude\faiz-mods` (folder lokal, tidak portabel)
- `nateherk-mods` → `C:\Users\Faiz Iqbal\.claude\nateherk-mods` (folder lokal, tidak portabel)
