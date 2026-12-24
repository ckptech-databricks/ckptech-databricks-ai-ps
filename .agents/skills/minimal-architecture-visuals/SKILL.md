---
name: minimal-architecture-visuals
description: Create, review, export and publish architecture diagrams, operating models, roadmaps and pre-sales workflows in the approved minimalist ChatGPT visual style. Use for requests for diagrams, visual explanations, SVG or PNG exports, or updates to the repository image library. Do not apply to unrelated artistic or photographic requests.
---

# Minimal architecture visuals

## Reference and intent
Use the user-approved operating model at [images/ai-augmented-architect-operating-model.svg](../../../images/ai-augmented-architect-operating-model.svg) as the canonical visual reference (repository-root path: `images/ai-augmented-architect-operating-model.svg`). Read it before designing if accessible. Match its clean visual language, not necessarily its exact topology. User-provided later references take precedence. Do not substitute a different artistic style just to obtain a file.

## Design system
- White canvas (#FFFFFF), off-white cards (#FAFAFA), thin neutral borders (#DEDEDE), optional final outcome card (#F1F1F1).
- Modern sans-serif stack: Inter, system UI, Segoe UI, Arial, sans-serif. Dark headings (#141414), muted descriptions (#606060); clear hierarchy, semibold headings, regular body.
- Reference canvas 1440 × 1024; adapt aspect ratio to content. Reference headings 29px, descriptions 24px, outer radius 20px, inner radius 14px, stroke 1.5px. Scale proportionally rather than shrinking text to fit.
- Use generous whitespace, consistent padding, equal-sized peer cards, centered alignment for simple flows, and balanced spacing. Wrap long labels deliberately; avoid clipping and overlapping arrows.
- Use thin outline icons with semantic accent colors: purple #8B5CF6 for AI, blue #397EE8 for people/platform, green #08743B for validation, neutral gray #606060 for arrows. Icons must have a purpose. Do not rely on color alone for meaning.
- Use simple arrows, explicit direction, and a clear reading order. Distinguish conceptual flows from data flows; label boundaries or trust zones when needed.
- No gradients, shadows, decorative waves, textures, 3D effects, pixel fonts, ornamental badges, or unnecessary illustrations.

## Workflow
1. Establish audience, purpose, verified components and relationships. Use provided architecture evidence; mark assumptions and unknowns. Never invent system integrations, product capabilities, measurements or approvals.
2. Prefer a native in-chat diagram when supported and useful. Preserve the approved style. For repository artifacts prefer a self-contained SVG with viewBox, title, desc, accessible contrast, editable text and vector icons. Use PNG only when a faithful high-resolution rendering is possible; HTML only for genuine interactivity. For image generation requests use the available image tool when appropriate with the same reference and style constraints.
3. Keep visible copy concise but accurate. Maintain a readable hierarchy and logical connectors. Avoid cramming a large architecture into one diagram; split into views if necessary.
4. Inspect the actual rendered artifact when a renderer is available. Verify labels, alignment, contrast, icon meaning, arrow directions, bounds, and absence of overlaps or truncation. For SVG check valid XML, no external dependencies, scripts, remote fonts or embedded credentials. A source check is not a visual inspection. For PNG check valid format, dimensions and visual fidelity.
5. Save with a descriptive kebab-case filename under `images/` in repository `ckptech-databricks/ckptech-databricks-ai-ps`, target branch `main`. Prefer one canonical artifact per diagram, with an optional PNG companion only if useful. Never overwrite an existing file without explicit permission; skip identical content or choose a distinct version when appropriate.
6. Publish only when the user has authorized publication in the current context and the connector permits it. This is a public repository: use synthetic or explicitly cleared content only; never publish customer secrets, internal diagrams, identifiers or proprietary evidence without authorization. Check target path and branch head; use an additive commit or explicitly authorized update, no force-push.
7. Verify the remote path, file content or blob hash, and commit. Report the actual result, file format and link. If rendering, export or publication fails, disclose the blocker and provide the best supported artifact; do not claim a direct screenshot export or successful push without evidence.

## Acceptance checklist
- Matches the approved minimalist reference; no unsolicited style change.
- Readable at normal presentation size, no clipping, overlap or ambiguous arrows.
- Architecture statements grounded; assumptions labeled.
- Artifact uses appropriate format and accessible labels.
- Public-content review complete before authorized publication.
- Remote verification completed or explicitly marked unavailable.

## Invocation example
`$minimal-architecture-visuals`

Create a Databricks pre-sales discovery-to-proof-of-value workflow. Use the approved operating-model aesthetic, show it in chat if supported, export an SVG, and publish the verified artifact to the repository images folder if authorized.

## Output
Return the visual, artifact format and filename, repository link and commit if published, plus any assumptions, unverified rendering or publishing limitations.

## V3.1 knowledge integration
Read repository-root `knowledge-base/integration.md` and use the minimal-architecture-visuals route in `knowledge-base/routing.json` to select relevant claims from `knowledge-base/claims.json`. Re-open applicable official sections; preserve scope, date, uncertainty and evidence gaps. KB claims do not substitute for customer-specific verification or approval.
