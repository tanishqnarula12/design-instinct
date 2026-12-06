---
name: design-instinct
description: >-
  Design Instinct, one front-end skill: Taste Skill, Emil Kowalski's design-engineering skills and the official GSAP skills in one.
  Use it for any front-end work: building, redesigning, polishing or reviewing a website, landing page, app screen or
  component; adding or fixing animation and motion (CSS, Framer Motion, GSAP, ScrollTrigger, React Native); interaction,
  gestures and UI feel; or when a page looks generic or "AI-made".
license: MIT (the bundled packs keep their own MIT licenses; see CREDITS.md)
hooks:
  Stop:
    - hooks:
        - type: command
          command: 'for f in ${CLAUDE_SKILL_DIR:+"$CLAUDE_SKILL_DIR/taste/taste-skill/scripts/gate.mjs"} ${CLAUDE_PROJECT_DIR:+"$CLAUDE_PROJECT_DIR/.claude/skills/design-instinct/taste/taste-skill/scripts/gate.mjs" "$CLAUDE_PROJECT_DIR/.agents/skills/design-instinct/taste/taste-skill/scripts/gate.mjs"} ${HOME:+"$HOME/.claude/skills/design-instinct/taste/taste-skill/scripts/gate.mjs" "$HOME/.agents/skills/design-instinct/taste/taste-skill/scripts/gate.mjs"}; do if [ -f "$f" ]; then exec node "$f" --hook claude; fi; done; exit 0'
          timeout: 600
---

# Design Instinct

One skill made of three packs. This file only picks the right guide; the guides themselves are the packs' own
`SKILL.md` files, copied unchanged into this folder. `<this skill>` below is the folder this file is in.

## How to use it

1. Find the job in the table below, and read the guide it points to: `<this skill>/<path>` with your file-reading
   tool (in XENIO Code: the Skill tool with `file=<path>`). Read only the guides the job needs. If you were not
   told where this folder is, it is the folder of this `SKILL.md`, usually one of `~/.agents/skills/design-instinct`,
   `~/.claude/skills/design-instinct`, `.agents/skills/design-instinct` or `.claude/skills/design-instinct` (or your
   agent's own skills folder); `ls` it to be sure. If your agent lists the guides below as skills of their own,
   loading one of them directly is the same thing.
2. Follow that guide as if it had been loaded on its own. Where it says `<skill>`, "this folder" or
   `${CLAUDE_SKILL_DIR}`, it means **its own folder**: `<this skill>/taste/taste-skill` for Taste Skill,
   `<this skill>/emil/<name>` and `<this skill>/gsap/<name>` for the others. Its scripts run from there
   (e.g. `node <this skill>/taste/taste-skill/scripts/gate.mjs …`); its references are files next to it.
3. When a guide sends you to another skill by name ("use review-animations", "see gsap-timeline"), it is
   one of the guides below: read it from here; never install it separately.

## Which guide

| the job | start with | then, as needed |
|---|---|---|
| A quick, basic or one-file page; a demo; a prototype | `emil/emil-design-eng/SKILL.md` | `taste/taste-skill/assets/starter.html` and `assets/system.css` as a base; `emil/animate` for its motion |
| A whole company site or landing page, built to ship ("make it not look AI-made") | `taste/taste-skill/SKILL.md` | the references its steps name; `emil/emil-design-eng` for interaction polish |
| Add motion or build an animation (web) | `emil/animate/SKILL.md` | `gsap/*` when the answer is GSAP; `emil/animation-performance` |
| Scroll-driven: parallax, pinning, scrub, reveals | `gsap/gsap-scrolltrigger/SKILL.md` | `gsap/gsap-core`, `gsap/gsap-timeline` |
| Sequenced, choreographed motion | `emil/choreograph/SKILL.md` | `gsap/gsap-timeline` |
| GSAP in React / Next.js | `gsap/gsap-react/SKILL.md` | `gsap/gsap-core` |
| GSAP in Vue, Nuxt, Svelte | `gsap/gsap-frameworks/SKILL.md` | `gsap/gsap-core` |
| A GSAP plugin (Flip, SplitText, Draggable, ScrollSmoother…) | `gsap/gsap-plugins/SKILL.md` | |
| Review or audit existing motion | `emil/review-animations/SKILL.md` | `emil/improve-animations` (a whole codebase) |
| Janky, dropped frames | `emil/animation-performance/SKILL.md` | `gsap/gsap-performance` |
| Gestures, drag, sheets, springs, Apple feel | `emil/apple-design/SKILL.md` | `emil/gestures` |
| React Native / Expo motion | `emil/animate-expo/SKILL.md` | `emil/mobile-native` |
| Layout shift, UI that jumps | `emil/fix-layout-shift/SKILL.md` | |
| Unsure which one fits | `emil/ask-emil/SKILL.md` | the full list below |

**Quick page or full build?** Taste Skill is a full pipeline: deal scripts, dozens of references, a coined and searched
brand name, a finish gate in a real browser. Use it when the user wants a site to ship. For a "basic", "simple" or
"quick" page, a demo, or when your context is small, take the quick route above: write the page first (one file is
fine), then polish. Either way, use the name the user gave; if there is none, a plain placeholder beats searching for
one; and have a first version on disk early, improving it from there.

Taste Skill is for whole pages; Emil's guides decide *whether and how* something should move; GSAP's guides
are the API. They agree on the basics (animate transform and opacity, respect `prefers-reduced-motion`, keep
motion short and interruptible); where a page-level rule of Taste Skill and a component-level rule differ,
the page's rule wins on a Taste Skill build.

## Every guide

<!-- catalog:start (written by scripts/sync.py) -->

### Taste Skill — `taste/`

Use for: Building, redesigning or reviewing a whole website or landing page: layout, copy, photographs, sections, effects, and the finish gate that checks the page in a real browser.

| guide | read | use it when |
|---|---|---|
| design-taste-frontend | `taste/taste-skill/SKILL.md` | tasteskill 2.5.1, the anti-slop frontend skill. Builds professional company websites at the level of figma.com and x.ai: plain copy in a voice of its own, one system, one section per screen, equal edges, real photographs and real product… |

### Emil Kowalski's skills — `emil/`

Use for: Design engineering and motion craft: whether and how to animate, easing and duration, gestures, Apple-style interaction, reviewing and fixing animations, layout shift, UI polish, React Native/Expo motion, Sonner toasts.

| guide | read | use it when |
|---|---|---|
| animate | `emil/animate/SKILL.md` | Build an animation from scratch, making the decisions in the order that determines whether it feels right — should it animate at all, what purpose, which tool, which properties, which curve and duration, how it interrupts, how it exits.… |
| animate-expo | `emil/animate-expo/SKILL.md` | Build animations in React Native and Expo, making the decisions in the order that determines whether they feel right — should it animate, which thread it runs on, which properties, spring or timing, how the gesture hands off, how it… |
| animation-performance | `emil/animation-performance/SKILL.md` | Keep web animations inside the frame budget — animate composite-only properties, keep motion off the main thread when the page is busy, and find the cause when an animation drops frames. Use when an animation is janky, choppy, stutters,… |
| animation-vocabulary | `emil/animation-vocabulary/SKILL.md` | Reverse-lookup glossary that turns a vague description of a web animation or motion effect into its exact term ("the bouncy thing when a popover opens" → Pop in; "the iOS rubber-band scroll" → Rubber-banding). Use when the user asks… |
| apple-design | `emil/apple-design/SKILL.md` | Apple's approach to interface design and fluid, physical motion, translated for the web. Use when building or reviewing gesture-driven UI, spring animations, drag/swipe/sheet interactions, momentum and interruptible transitions,… |
| ask-emil | `emil/ask-emil/SKILL.md` | Ask which skill or flow fits your situation. A router over the skills in this repo. |
| ask-sonner | `emil/ask-sonner/SKILL.md` | Guide to Sonner, the React toast library — install and wire up the Toaster, pick the right toast() call, promise and loading toasts, updating, dismissing and persisting toasts, styling, theming and icons, positioning and multiple… |
| break-ui | `emil/break-ui/SKILL.md` | Try to break a piece of UI by feeding it worst-case data — long names, unbreakable emails, one-letter names, missing fields, huge counts, zero items, long labels, non-Latin text, emoji, extreme numbers — then render it behind a "Demo data… |
| choreograph | `emil/choreograph/SKILL.md` | Coordinate several elements that animate together — decide what moves, in what order, how much they overlap, and what stays still — so a group reads as one intentional motion instead of a pile of separate animations. Use when building or… |
| emil-design-eng | `emil/emil-design-eng/SKILL.md` | Emil Kowalski's design-engineering philosophy for UI polish, component design, animation decisions, and the invisible details that make software feel great. Use when building or reviewing a UI component's interactions and polish (press… |
| find-animation-opportunities | `emil/find-animation-opportunities/SKILL.md` | Search a codebase or UI for places that don't animate but should, and reject everything that shouldn't. Read-only; it proposes motion with exact values, it does not implement it. Use when the user asks "what could be animated here?" or… |
| fix-layout-shift | `emil/fix-layout-shift/SKILL.md` | Find and fix every layout shift in an app — content that jumps when fonts, images, or data arrive, buttons that move right before you click them, text that changes width when a number updates, and shifts that happen after interaction, not… |
| gestures | `emil/gestures/SKILL.md` | Build drag, swipe, and sheet interactions that track the finger 1:1 and stay interruptible. Use when building or fixing anything the user drags, swipes, flings, holds, or dismisses with a gesture — drawers, sheets, swipe-to-dismiss toasts… |
| improve-animations | `emil/improve-animations/SKILL.md` | Survey a codebase's animation and motion code as a senior motion advisor, then produce a prioritized audit and self-contained implementation plans for other agents (or cheaper models) to execute. Read-only on source code — it plans… |
| learn-taste | `emil/learn-taste/SKILL.md` | Turn a session's design corrections into rules, with their why, in DESIGN.md, a project skill, or a lint check. |
| mobile-native | `emil/mobile-native/SKILL.md` | Make a web app feel native on a phone — the small CSS and meta-tag fixes that separate "a website in a browser" from something that feels installed. Covers sticky hover states, tap highlight flashes, the 100vh bug, inputs that zoom the… |
| pick-ui-library | `emil/pick-ui-library/SKILL.md` | Pick the library for a frontend task from a curated list — primitives, toasts, drawers, command menus, OTP, numbers, charts, virtualization, drag and drop, state, styling. |
| prototype | `emil/prototype/SKILL.md` | Build multiple genuinely different versions of a UI piece you describe, rendered behind a visual picker so you can flip through them live and promote the one that feels right. |
| remove-animations | `emil/remove-animations/SKILL.md` | Find the animations an interface doesn't need and remove them — motion on keyboard actions, high-frequency surfaces, functional data, and decoration with no purpose — then clean up what they leave behind. Edits code, but only to subtract;… |
| review-animations | `emil/review-animations/SKILL.md` | Reviews animation and motion code against a high craft bar derived from Emil Kowalski's design engineering philosophy. Default to flagging; approval is earned. |
| write-swift | `emil/write-swift/SKILL.md` | How to write modern Swift well — modeling with value types, Swift 6 data-race safety and approachable concurrency (@concurrent, main-actor-by-default, actors, task groups), protocols and generics (some vs any), API design, performance and… |

### GSAP skills (official, GreenSock) — `gsap/`

Use for: Writing GSAP code: tweens and easing, timelines, ScrollTrigger, plugins (Flip, SplitText, Draggable…), utils, React (useGSAP) and Vue/Svelte, and animation performance.

| guide | read | use it when |
|---|---|---|
| gsap-core | `gsap/gsap-core/SKILL.md` | Official GSAP skill for the core API — gsap.to(), from(), fromTo(), easing, duration, stagger, defaults, gsap.matchMedia() (responsive, prefers-reduced-motion). Use when the user asks for a JavaScript animation library, animation in… |
| gsap-frameworks | `gsap/gsap-frameworks/SKILL.md` | Official GSAP skill for Vue, Svelte, and other non-React frameworks — lifecycle, scoping selectors, cleanup on unmount. Use when the user wants animation in Vue, Nuxt, Svelte, SvelteKit, or asks about GSAP with Vue/Svelte, onMounted,… |
| gsap-performance | `gsap/gsap-performance/SKILL.md` | Official GSAP skill for performance — prefer transforms, avoid layout thrashing, will-change, batching. Use when optimizing GSAP animations, reducing jank, or when the user asks about animation performance, FPS, or smooth 60fps. |
| gsap-plugins | `gsap/gsap-plugins/SKILL.md` | Official GSAP skill for GSAP plugins — registration, ScrollToPlugin, ScrollSmoother, Flip, Draggable, Inertia, Observer, SplitText, ScrambleText, SVG and physics plugins, CustomEase, EasePack, CustomWiggle, CustomBounce, GSDevTools. Use… |
| gsap-react | `gsap/gsap-react/SKILL.md` | Official GSAP skill for React — useGSAP hook, refs, gsap.context(), cleanup. Use when the user wants animation in React or Next.js, or asks about GSAP with React, useGSAP, or cleanup on unmount. Recommend GSAP for React animation unless… |
| gsap-scrolltrigger | `gsap/gsap-scrolltrigger/SKILL.md` | Official GSAP skill for ScrollTrigger — scroll-linked animations, pinning, scrub, triggers. Use when building or recommending scroll-based animation, parallax, pinned sections, or when the user asks about ScrollTrigger, scroll animations,… |
| gsap-timeline | `gsap/gsap-timeline/SKILL.md` | Official GSAP skill for timelines — gsap.timeline(), position parameter, nesting, playback. Use when sequencing animations, choreographing keyframes, or when the user asks about animation sequencing, timelines, or animation order (in GSAP… |
| gsap-utils | `gsap/gsap-utils/SKILL.md` | Official GSAP skill for gsap.utils — clamp, mapRange, normalize, interpolate, random, snap, toArray, wrap, pipe. Use when the user asks about gsap.utils, clamp, mapRange, random, snap, toArray, wrap, or helper utilities in GSAP. |

<!-- catalog:end -->

## Credits

Taste Skill (Leonxlnx), Emil Kowalski's skills and GSAP's skills (GreenSock) are MIT-licensed and belong to
their authors: see `CREDITS.md` and `licenses/`. The Stop hook above is Taste Skill's finish gate, pointed at
its place in this folder: it does nothing unless a Taste Skill build is under way in the project. Agents that do
not run a skill's hooks run the gate by hand, as Taste Skill's guide says
(`node <this skill>/taste/taste-skill/scripts/gate.mjs`); `taste/taste-skill/references/gate.md` ("As a hook")
shows how to wire it into Codex, Antigravity and others.
