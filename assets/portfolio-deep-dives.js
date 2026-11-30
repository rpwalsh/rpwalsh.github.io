export default {
  "castlehale": {
    "id": "castlehale",
    "title": "Castlehale Press",
    "repo": "castlehalepress",
    "summary": "I founded an independent publishing house and built the infrastructure that runs it: catalog and edition management, author operations, direct commerce, secure EPUB delivery, print fulfillment records, rights administration and international distribution. Six original Western novels are in distribution; my engineering catalog comprises 148 titles.",
    "heading": "Publishing as an operational system",
    "intro": "Publishing involves the independent lifecycles of authors, rights, books, editions, assets, commercial transactions and fulfillment. I built the infrastructure that coordinates those operations.",
    "flow": [
      "Authors and catalog",
      "Edition and rights records",
      "Commerce and payment events",
      "Private delivery and fulfillment"
    ],
    "architecture": "The Cloudflare application separates public, author, administrative, media and payment operations. D1 migrations preserve the evolving domain model; R2 holds media and private deliverables. Stripe and PayPal integration handle transaction events and reconciliation. Author invitations, role management and encrypted provider credentials support publishing operations.",
    "decision": "Catalog and editions are separate from delivery entitlements. That separation lets the same intellectual property be offered through different formats, storefronts and fulfillment channels without turning payment callbacks into the publishing domain model.",
    "verification": "The catalog, authorship, cover completeness and SEO checks verify the published representation. Distribution spans print-on-demand, ebook retailers and library lending; the publisher controls its direct commerce infrastructure.",
    "refs": [
      "functions/api/[[path]].ts",
      "functions/lib/stripe-commerce.ts",
      "scripts/build-public-snapshot.mjs"
    ],
    "images": []
  },
  "stay": {
    "id": "stay",
    "title": "StayPracticed",
    "repo": "code-wizard",
    "summary": "A commercial software engineering practice platform that combines a multi-language execution and assessment system with a 20-subject, 400-unit curriculum. Browser runtimes, a paired native connector and an offline desktop workstation share typed execution contracts; local learning evidence, passkey authentication and signed content entitlements support the commercial product.",
    "heading": "Execution infrastructure and learner-owned state",
    "intro": "StayPracticed combines interactive curriculum, executable workspaces and commercial access controls. Its browser and native execution paths preserve a common learning experience while keeping detailed learner source and attempt history local.",
    "flow": [
      "Curriculum and signed access",
      "Browser or contained native runtime",
      "Bounded execution and test evidence",
      "Local progress and offline workstation"
    ],
    "architecture": "The process runner manages child processes, bounded output, cancellation and process-tree termination. The desktop ContainedRuntime implements a shared language runtime contract for execution, tests, tracing, formatting and linting, with authorization tied to signed leases. The workstation integrates SQLite progress storage, encrypted activation records and native-runtime resources. Browser implementations include SQL and security exercise runtimes. Cloudflare D1 and R2 support authenticated content delivery and account operations; the billing and commerce modules manage checkout, provider reconciliation, entitlement changes and webhook processing.",
    "decision": "Execution, content access and learner evidence are separate architectural boundaries. Native execution is not just another editor tab: it has a process lifecycle, authorization and output constraints. Protected packs and signed entitlements connect the hosted business to offline operation without requiring detailed learner code to leave the device.",
    "verification": "The private source contains execution, curriculum, browser, native-host, desktop packaging and API verification infrastructure. The project documents live passkey, content-access, account-deletion and anonymous-practice checks; the native packaging scripts include installer and workstation acceptance paths.",
    "refs": [
      "packages/execution/src/process-runner.ts",
      "apps/desktop/src/contained-runtime.ts",
      "apps/desktop/src/workstation.ts",
      "apps/api/src/content-delivery.ts",
      "apps/api/src/commerce.ts",
      "apps/api/src/billing.ts"
    ],
    "images": [
      "stay-practiced-desktop.jpg",
      "stay-practiced-stats.jpg"
    ],
    "privateRepo": true
  },
  "risklab": {
    "id": "risklab",
    "title": "RiskLab",
    "repo": "risklab-ui",
    "summary": "An independently developed application engineering ecosystem: cross-framework UI infrastructure, analytical rendering engines, a typed atomic styling compiler and generated vector iconography. Each layer is distributed as reusable software rather than being tied to one application.",
    "heading": "Infrastructure beneath the application",
    "intro": "The four libraries separate interaction, rendering, presentation compilation and visual primitives. The same architectural components support multiple analytical products.",
    "flow": [
      "Application requirements",
      "UI and workbench state",
      "Charts and rendering",
      "Styler and iconography"
    ],
    "architecture": "RiskLab includes seven UI framework surfaces, a chart engine with analytical plugins and native WebGL scenes, deterministic styling compilation and a generated SVG system. This portfolio consumes the component, styling and icon infrastructure.",
    "decision": "Separating framework integration from analytical and presentation contracts allows applications to adopt the infrastructure without being forced into one framework. The published packages make those boundaries concrete.",
    "verification": "The repositories contain framework adapters, package build and release workflows, consumer integration tests and interactive catalogs.",
    "refs": [
      "ui/react/src/workbench/components.tsx",
      "ui/vanilla/src/data-display/DataGridAdvanced.ts"
    ],
    "images": [
      "risklab-ui-catalog.png",
      "risklab-charts-catalog.png"
    ]
  },
  "ui": {
    "id": "ui",
    "title": "risklab-ui",
    "repo": "risklab-ui",
    "summary": "Cross-framework application infrastructure with advanced data grids, forms, inspectors and coordinated workbench state across seven UI ecosystems.",
    "heading": "Application state and interaction",
    "intro": "Complex analytical interfaces require consistent interaction contracts beyond individual controls.",
    "flow": [
      "Data and user intent",
      "Filters and selection state",
      "Workbench layout",
      "Framework-specific rendering"
    ],
    "architecture": "The advanced grid implements sorting, filtering, column pinning and resizing, editing, selection, export and view restoration. Workbench controls share query, time-window, filter and entity-inspection state. Framework packages cover React, Vue, Svelte, Angular, Lit, Solid and vanilla Web Components.",
    "decision": "Shared workbench state lets inspectors, filters and visual surfaces participate in the same interaction without every individual application inventing its own coordination model.",
    "verification": "The component catalog and framework packages expose the same engineering vocabulary across frontend stacks; release and consumer tests cover packaging and integration.",
    "refs": [
      "ui/vanilla/src/data-display/DataGridAdvanced.ts",
      "ui/react/src/workbench/components.tsx"
    ],
    "images": [
      "risklab-ui-catalog.png"
    ]
  },
  "charts": {
    "id": "charts",
    "title": "risklab-charts",
    "repo": "risklab-charts",
    "summary": "An analytical visualization engine with statistical transformations, rendering pipelines, interactive chart families and native WebGL terrain and graph scenes.",
    "heading": "From data to rendered analysis",
    "intro": "The chart engine owns configuration, data processing, interaction, rendering and plugin orchestration.",
    "flow": [
      "Series and configuration",
      "Data pipeline and statistics",
      "Chart and scene geometry",
      "Renderer and interaction"
    ],
    "architecture": "The statistics plugin implements six regression families, moving averages, RSI and MACD. The WebGL terrain scene builds tiled geometry, projection matrices, elevation mapping and normals; the graph scene normalizes nodes and links and renders animated traversal and interactive path selection.",
    "decision": "The engine separates data transformations from render geometry and user interaction. Terrain tiles and viewport visibility reduce unnecessary GPU submission, while the statistical layer can express analytical overlays within the chart pipeline.",
    "verification": "The repository contains dozens of chart implementation files and corresponding test files. The rendering and analytical code is directly inspectable.",
    "refs": [
      "src/core/Engine.ts",
      "src/scenes/Terrain3DScene.ts",
      "src/scenes/Graph3DScene.ts",
      "src/plugins/StatisticsPlugin.ts"
    ],
    "images": [
      "risklab-charts-catalog.png"
    ]
  },
  "styler": {
    "id": "styler",
    "title": "risklab-styler",
    "repo": "risklab-styler",
    "summary": "A typed atomic styling compiler and runtime with deterministic class generation, variant composition, theme contracts, server extraction and hydration.",
    "heading": "Compile design contracts into presentation",
    "intro": "Styler transforms structured application presentation into reusable atomic rules.",
    "flow": [
      "Typed style document",
      "Validate and flatten",
      "Deterministic class registry",
      "CSS and hydration manifest"
    ],
    "architecture": "The compiler accepts versioned JSON style documents and validates selectors and tokens. The registry hashes property, value and selector signatures, handles collisions, emits rules and supports isolated server collection and runtime hydration. Variants and conflict-aware composition provide reusable application design contracts.",
    "decision": "Deterministic generation lets a server and client agree on rule identity. Atomic composition and registry isolation allow the same design contracts to be compiled at build time or consumed by a runtime.",
    "verification": "Compiler, registry, consumer and browser hydration tests accompany the implementation. This portfolio uses its generated presentation rules.",
    "refs": [
      "src/compiler.ts",
      "src/registry.ts",
      "src/server.ts"
    ],
    "images": [
      "risklab-styler-catalog.png"
    ]
  },
  "icons": {
    "id": "icons",
    "title": "risklab-icons",
    "repo": "risklab-icons",
    "summary": "A generated SVG iconography system with more than 500 assets, consistent geometric grammar, typed rendering, metadata search and sprite distribution.",
    "heading": "A programmable visual language",
    "intro": "A geometric generation pipeline produces consistent assets and multiple consumption formats.",
    "flow": [
      "Base glyph geometry",
      "Generation and metadata",
      "SVG files and symbol sprite",
      "Typed or custom-element rendering"
    ],
    "architecture": "The generation script constructs paths, lines, circles and rectangles from original base glyphs. It generates the asset library and registry; the runtime supports current-color rendering, accessible labels, search and custom elements.",
    "decision": "One geometric grammar governs the individual files, combined sprite and runtime rendering interfaces. The distribution formats serve both component applications and progressive enhancement.",
    "verification": "The catalog exposes the generated artwork and metadata, with runtime, package-consumer and browser tests in the repository.",
    "refs": [
      "scripts/generate.mjs",
      "src/index.ts"
    ],
    "images": [
      "risklab-icons-catalog.png"
    ]
  },
  "scce": {
    "id": "scce",
    "title": "SCCE",
    "repo": "SCCE",
    "summary": "The Self-Contained Cognitive Engine implements CPU-based cognitive computation through persistent knowledge graphs, learned language structures, evidence-bound reasoning and program construction. Its runtime coordinates source ingestion, planning, response composition and local actions without an external language-model inference service.",
    "heading": "Explicit cognitive computation",
    "intro": "SCCE represents knowledge, evidence and program intent as inspectable structures that persist across sessions.",
    "flow": [
      "Documents, code and dialogue",
      "Persistent evidence and graph",
      "Interpretation and planning",
      "Composition or execution"
    ],
    "architecture": "The production turn runtime coordinates requirement modeling, learned language patterns, evidence admission, candidate processing and response composition. Graph retrieval implements evidence-based slice acquisition, source-anchor retrieval, morphology indexes, cache management and single-flight coordination. The program planner represents intent, target capabilities, construction selection and source emission.",
    "decision": "Evidence admission, planning and response composition are distinct runtime responsibilities. Persistence retains learned structure and outcomes across sessions, while source identity and graph retrieval provide an inspectable path from input to computational decisions.",
    "verification": "The kernel, PostgreSQL adapters, workbench, local API, CLI and VS Code integration share the same persistent runtime. Dedicated evaluation and repair tooling provides inspectable measures of behavior.",
    "refs": [
      "packages/kernel/src/production-turn-runtime.ts",
      "packages/kernel/src/program-planner.ts",
      "packages/kernel/src/runtime-graph-retrieval.ts"
    ],
    "images": [
      "scce-workbench.png",
      "scce-vscode.png"
    ]
  },
  "os": {
    "id": "os",
    "title": "LaplacianOS",
    "repo": "LaplacianOS",
    "summary": "A Rust operating system that boots and runs on x86-64 and AArch64. Its capability-oriented kernel implements process isolation, virtual memory, networking and protected services; the system includes native graphics infrastructure, a GLSL interpreter and a temporal graph substrate for predictive system control.",
    "heading": "From boot to native computation",
    "intro": "LaplacianOS implements operating-system infrastructure, application execution and predictive state within one architecture.",
    "flow": [
      "UEFI and hardware",
      "Kernel memory, IPC and TCP",
      "Protected services and graph",
      "Graphics SDK and native apps"
    ],
    "architecture": "The address-space module implements per-process page tables, ELF loading, demand paging, anonymous and file-backed mappings, shared memory and eviction. The kernel TCP state machine implements connection lifecycle, receive buffers, retransmission and SYN-cookie handling. The graphics SDK includes a GLSL parser and interpreter for shader expressions and execution.",
    "decision": "Memory, networking and graphics are independent system facilities rather than application libraries layered over an existing desktop OS. The graph substrate connects operating-system observations to predictive control while preserving boundaries between the kernel and protected services.",
    "verification": "The kernel graph digital twin tracks sensor observations, state histograms, prediction intervals, drift and errors. Protected userspace separates computationally expensive services from bounded kernel work. The repository includes application SDKs and verification infrastructure.",
    "refs": [
      "kernel/src/mm/address_space.rs",
      "kernel/src/net/tcp.rs",
      "sdk/gl-sdk/src/glsl_interp.rs",
      "kernel/src/graph/twin.rs"
    ],
    "images": []
  },
  "dispatch": {
    "id": "dispatch",
    "title": "DispatchLayer",
    "repo": "DispatchLayer",
    "summary": "An electrical-generation forecasting and decision-support platform combining physics-informed models, historical resource data, probabilistic forecast bands, spectral diagnostics and operational decision ranking.",
    "heading": "From physical observation to operational decisions",
    "intro": "Forecasting is joined to historical validation and the economics of operating generation assets.",
    "flow": [
      "Weather and resource history",
      "Generation models",
      "Forecast bands and validation",
      "Decision ranking"
    ],
    "architecture": "The software separates adapters, connectors, domain models, forecasting, predictive computation, anomaly detection, simulation and dispatch. Its decision ranker scores recommendations using expected operational value, priority and battery-related decisions.",
    "decision": "A forecast is an input to an operational decision, not the decision itself. The platform carries uncertainty and historical error into its presentation and separates expected production from the ranking of operational actions.",
    "verification": "The documented evaluation covers ten solar and wind sites with five years of hourly history and a distinct holdout year. The interface exposes forecast intervals, residual distributions and bias diagnostics.",
    "refs": [
      "packages/predictive/src/dispatchlayer_predictive/decision_ranker.py",
      "apps/api/src/dispatchlayer_api/routes/sites.py"
    ],
    "images": [
      "dispatchlayer-full.png"
    ]
  },
  "bao": {
    "id": "bao",
    "title": "Bao1702",
    "repo": "dm-1702b-configurator",
    "summary": "A radio programming and configuration suite built through independent analysis of DM-1702 binary communication and codeplug formats. Native serializers, protocol-session control, compatibility checks and backup-before-write workflows support desktop and command-line operation.",
    "heading": "Binary interoperability under controlled writes",
    "intro": "Radio configuration requires reconstructing the data format and protocol while protecting the target device.",
    "flow": [
      "Device and binary capture",
      "Typed parsing and serialization",
      "Validation and backup",
      "Controlled device session"
    ],
    "architecture": "The stock CPS session implements radio identification, startup, transfer-mode transitions, read and write operations, re-handshaking and disposal. Native image readers and serializers represent codeplug records; protocol and transport abstractions support independently testable communication.",
    "decision": "Binary reconstruction, device session control and user presentation have separate responsibilities. The write path is explicitly guarded by validation, target identification and backup rather than relying on the UI to prevent a damaging operation.",
    "verification": "The source includes compatibility gates, exact-size validation, self-parse checks and round-trip tests. Unknown targets remain read-only according to the compatibility policy.",
    "refs": [
      "src/Bao1702.Protocol/Stock/StockCpsSession.cs",
      "src/Bao1702.ReverseEngineering/Helpers/Dm1702NativeImageReader.cs",
      "tests/Bao1702.Tests/Protocol/StockCpsSessionTests.cs"
    ],
    "images": [
      "bao1702-desktop.jpg"
    ]
  },
  "vote": {
    "id": "vote",
    "title": "Blockchain Voting System",
    "repo": "blockchain-voting-system",
    "summary": "A cryptographic voting and multi-tenant governance platform integrating Groth16 token-validity proofs, Poseidon commitments, challenge-bound nullifiers, Shamir secret sharing, signed administrative operations and an independent verifier.",
    "heading": "Cryptographic eligibility and auditability",
    "intro": "The architecture separates electoral operations from cryptographic evidence and verification.",
    "flow": [
      "Eligibility credential",
      "Commitment and token proof",
      "Ballot and signed events",
      "Audit and verifier"
    ],
    "architecture": "The crypto engine implements finite-field arithmetic for secret sharing, commitment and Merkle structures, eligibility credentials and proof interfaces. Groth16 is implemented for token validity. Governance, administrative operations and election presentation share the backend.",
    "decision": "The cryptographic operations are integrated into the application’s eligibility and governance lifecycle. Independent verification and explicit proof categories allow the implementation to be assessed at the level of specific security properties.",
    "verification": "The repository includes circuits, a verifier and end-to-end ballot protocol tests. Vote-validity and tally-correctness proof interfaces use fallback mechanisms; the chain anchor is a locally computed digest. The platform is not certified for public elections.",
    "refs": [
      "backend/src/crypto/engine.ts",
      "backend/circuits/README.md",
      "backend/src/__tests__/e2e/ballot-protocol.test.ts"
    ],
    "images": [
      "blockchain-voting-verify.jpg"
    ]
  },
  "encounter": {
    "id": "encounter",
    "title": "Encounter Lab",
    "repo": "encounter-lab",
    "summary": "A server-authoritative simulation engine with transactional command execution, expected-version validation, command fingerprints, persisted events and committed-state synchronization across GraphQL and SignalR. A Three.js client renders the resulting combat state.",
    "heading": "Authoritative state and transactional recovery",
    "intro": "The simulation implements state-consistency problems found in transactional business systems.",
    "flow": [
      "Client intent",
      "Normalize and validate version",
      "Transactional store and events",
      "Committed-state reconciliation"
    ],
    "architecture": "CombatService normalizes and fingerprints commands, validates expected versions and coordinates authoritative outcomes. SqliteCombatStore persists snapshots, events and processed commands. Notifications follow committed changes, and the client reconciles server state instead of independently deciding outcomes.",
    "decision": "The client transmits intent rather than inventing state. Expected versions and command fingerprints protect transaction boundaries, and persistent records allow the system to reconcile committed state after retries or interruption.",
    "verification": "Domain, API, frontend and accessibility tests exercise the implementation. The architecture makes command boundaries and recovery behavior inspectable.",
    "refs": [
      "src/EncounterLab.Application/CombatService.cs",
      "src/EncounterLab.Infrastructure/SqliteCombatStore.cs",
      "tests/EncounterLab.Api.Tests/GraphQlTests.cs"
    ],
    "images": [
      "encounter-lab-player.png",
      "encounter-lab-app.jpg"
    ]
  },
  "mission": {
    "id": "mission",
    "title": "RiskLab Mission",
    "repo": "risklab-mission",
    "summary": "An operational application engineering platform with a typed scenario engine, ten domain-specific workbench templates, seven framework surfaces and a configurable application-scaffolding CLI. Its spatial demonstration integrates terrain, tracks, signals and video using RiskLab rendering infrastructure.",
    "heading": "Operational application architecture",
    "intro": "Mission turns reusable analytical primitives into configurable application starters and coordinated operational workbenches.",
    "flow": [
      "Typed scenario and observations",
      "Template and layout contract",
      "Charts and workbench state",
      "Generated application starter"
    ],
    "architecture": "The scenario engine constructs sensors, observations, tracks, signals, facilities, events, alerts, evidence, replay bookmarks and operational summaries. MissionTemplateView composes RiskLab charts with shared filtering, time ranges, entity inspection, panel layout and evidence views. Ten templates cover track analysis, sensor fleets, alert triage, replay, environmental operations, spectrum, networks, infrastructure and evidence.",
    "decision": "Mission’s configuration is part of the product: templates and scaffold plans define application boundaries before the generated application is built. The resulting workbench consumes typed scenario data through shared interaction and visualization infrastructure.",
    "verification": "The CLI resolves framework, template, layout, data preset and theme selections into a scaffold plan. The repository includes scaffold tests and framework-specific adapters. The live spatial demonstration uses synthetic data.",
    "refs": [
      "packages/core/src/scenario.ts",
      "packages/core/src/types.ts",
      "mission/react/src/templates.tsx",
      "packages/mission/src/scaffold.ts",
      "packages/mission/src/cli.ts"
    ],
    "images": [
      "risklab-mission.jpg"
    ]
  },
  "slop": {
    "id": "slop",
    "title": "SlopBlocker",
    "repo": "slopblocker",
    "summary": "A local browser content-forensics system combining statistical text analysis, metadata inspection, video and audio signal analysis, explainable classification and user feedback.",
    "heading": "Transparent content forensics",
    "intro": "Classification is expressed through inspectable statistical and forensic signals.",
    "flow": [
      "Page content and media",
      "Text and signal features",
      "Weighted classification",
      "Evidence and feedback"
    ],
    "architecture": "The text scorer combines stylometry, lexical statistics, repetition, sentence cadence and character forensics. Video analysis includes frame acquisition, frequency spectra, DCT anomalies, noise, periodicity and color consistency. The extension presents contributing indicators and accepts local feedback.",
    "decision": "Named feature channels make individual classification signals inspectable. Local processing avoids shipping browsing content to a remote inference service and lets the interface present the reasons behind a score.",
    "verification": "The repository reports held-out text AUROC of 0.919 on HC3 and 0.801 on RAID. The interface reports signals and likelihood, not proof of authorship.",
    "refs": [
      "src/slop-score.js",
      "src/deepfake-detector.js",
      "test/benchmark.mjs"
    ],
    "images": [
      "slopblocker-detection.png"
    ]
  },
  "receipt": {
    "id": "receipt",
    "title": "Receipt Wrangler (Android)",
    "repo": "receipt_wrangler_android",
    "summary": "A native, offline document and financial-workflow application integrating on-device OCR, duplicate scoring, receipt reconciliation, batch organization, evidence-bearing PDF reports and portable backups without cloud synchronization.",
    "heading": "Local document lifecycle",
    "intro": "Receipt data remains under user control from capture through correction and reporting.",
    "flow": [
      "Camera and document import",
      "OCR and validation",
      "Duplicate reconciliation",
      "Reports and portable backup"
    ],
    "architecture": "The repository layer implements import, cleanup, merging, category and status changes, project organization and backup restoration. Duplicate scoring combines normalized merchants, token overlap and date comparisons. Reporting includes CSV, PDF evidence packets and specialized gig-economy financial calculations.",
    "decision": "The application treats OCR as one stage in a larger workflow. Extracted fields can be validated and corrected, duplicate records reconciled, and the resulting financial records exported with their supporting evidence.",
    "verification": "The Android implementation includes validator, workflow and instrumented batch-operation tests. Processing and storage remain local; exports are user-controlled.",
    "refs": [
      "app/src/main/java/com/walshtech/receiptwrangler/repo/ReceiptRepository.kt",
      "app/src/main/java/com/walshtech/receiptwrangler/ocr/ReceiptOcrEngine.kt"
    ],
    "images": []
  },
  "obd": {
    "id": "obd",
    "title": "Onboard Diagnostics Tool",
    "repo": "onboarddiagnosticstool",
    "summary": "A browser-native vehicle diagnostic system implementing direct ELM327 communication over Web Bluetooth, live OBD-II telemetry, trouble-code management, freeze-frame retrieval and raw protocol inspection.",
    "heading": "Browser-to-vehicle communication",
    "intro": "The browser manages a physical diagnostic session rather than displaying data from a remote API.",
    "flow": [
      "Vehicle and ELM327",
      "Bluetooth session",
      "OBD-II command decoding",
      "Telemetry and diagnostic UI"
    ],
    "architecture": "The central service manages adapter discovery, initialization, command transmission, timeouts, PID retrieval, stored codes, freeze-frame data, VIN and calibration identification. Application configuration defines supported diagnostic parameters and vehicle profiles.",
    "decision": "The device protocol is encapsulated in a service that translates adapter responses into application data. The browser UI can display telemetry and issue diagnostic operations without an intervening cloud service.",
    "verification": "The communication service and diagnostic interface are separately inspectable. Adapter and vehicle support depend on connected hardware.",
    "refs": [
      "src/services/OBD2Service.js",
      "src/config/pidDefinitions.js"
    ],
    "images": [
      "onboarddiagnostics-dashboard.jpg"
    ]
  },
  "slot": {
    "id": "slot",
    "title": "SLOT.MACHINE / Agentic Guardrails",
    "repo": "agentic_guardrails",
    "summary": "A fully implemented Electron slot-machine simulation and an executable agent-assisted engineering governance system. A configuration-driven game engine owns outcomes and credit transactions in the main process; a responsive React renderer provides animated reels, themes, procedural audio and play history. AST checks, tool-time hooks, protected-file policies and verification gates enforce development constraints independently of written agent instructions.",
    "heading": "A working application and its engineering control plane",
    "intro": "SLOT.MACHINE has two distinct architectural achievements: a configurable desktop game and the development-time enforcement mechanisms that protect its design. The controls are implemented as software and are tested independently of the game.",
    "flow": [
      "Renderer input and animation",
      "Validated Electron IPC boundary",
      "Configuration-driven domain and persistence",
      "Independent development enforcement"
    ],
    "architecture": "GameEngine runs in Electron’s main process and consumes injected randomness and a persistence port. The configuration describes reels, rows, paylines, symbol weights and payout rules as data; the evaluator applies ordered rule precedence without hard-coding the original machine shape. SQLite persists players, games and spins. IPC validates renderer inputs; the renderer mirrors engine state and orchestrates staggered reel stops, themes and procedural audio rather than computing outcomes. The engineering governance layer includes TypeScript AST checks for type escape hatches and import boundaries, pre-tool edit protection, a tested shell-command classifier and a verification runner that distinguishes passed, failed and unexecuted checks.",
    "decision": "The architecture separates game policy from presentation and development policy from advisory prompts. Changing a theme cannot alter game rules; adding a new machine shape does not require a new domain engine. Agent-written changes are subjected to mechanical checks rather than relying on the agent to remember instructions or certify its own work.",
    "verification": "The repository reports 252 unit tests and nine Electron integration/end-to-end tests, with type checking, linting, build and agent-compliance checks passed on its submitted commit. Its screenshot harness documents seven viewport sizes across two machine configurations and accessibility checks in five application states. These are repository-recorded results; the packaging target is explicitly distinguished from the checks that were executed.",
    "refs": [
      "src/main/game/engine.ts",
      "src/main/game/configuration.ts",
      "src/main/game/rules.ts",
      "src/main/ipc.ts",
      "scripts/agent/check.mjs",
      "scripts/agent/destructive.mjs",
      "scripts/agent/verify.mjs",
      ".claude/hooks/guard-prohibited-edit.mjs",
      "src/renderer/src/hooks/useSpinOrchestrator.ts",
      "docs/AI_ENGINEERING.md",
      "docs/REVIEWER_GUIDE.md"
    ],
    "images": [
      "https://raw.githubusercontent.com/devgrrl/agentic_guardrails/44232433da3ef151eea9ee2741b13724dc95aa85/docs/screenshots/04-wide-jackpot.png",
      "https://raw.githubusercontent.com/devgrrl/agentic_guardrails/44232433da3ef151eea9ee2741b13724dc95aa85/docs/screenshots/18-extended-idle.png",
      "https://raw.githubusercontent.com/devgrrl/agentic_guardrails/44232433da3ef151eea9ee2741b13724dc95aa85/docs/screenshots/11-compact-win.png"
    ]
  }
};
