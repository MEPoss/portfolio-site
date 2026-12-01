# Treedom Design System

Creating scalable design infrastructure that reduced development time by 30% while unifying experiences across platforms.
- My Role: Co-Lead Designer
- Duration: Jul 2021 - Present
- Platform: Figma + Storybook
- Collaborators: 2 Designers, 4 Frontend Engineers, Marketing Team, Product Managers

## Overview

The Treedom Design System unified design language across B2C and B2B products, establishing a single source of truth for design decisions. As system lead, I transformed fragmented components into cohesive, scalable infrastructure used by the entire product org.

## Problem Statement

Design inconsistencies across products caused 40% development rework, diluted brand presence, and increased QA cycles. Teams worked in silos, recreating similar components with different implementations: the same button existed in seven variations across the codebase.

## Discovery Phase

To understand the full scope of fragmentation, I audited 250+ components across platforms, interviewed 15 team members about pain points, and analyzed development velocity metrics over 6 months.
**Duplication everywhere:** 7 button variants, 4 color tokens named differently across repos
**Handoff friction:** Designers and engineers spent 30% of sprint time resolving spec ambiguity
**Brand dilution:** Marketing, B2B, and B2C surfaces felt like different products
**Fear of breaking things:** Engineers avoided reusing components due to unknown side effects
How might we establish a shared foundation without halting product delivery?

### Audit & token strategy

I ran a full component audit, tagging each element by usage frequency and duplication count. This gave us a prioritized migration roadmap that fixed the most-used components first for maximum leverage with minimum disruption.

### Design Decisions

Design token layer
Semantic tokens (color/spacing/typography) as the single source of truth, consumed identically in Figma and Storybook.
Component API contracts
Every component documented with variants, states, and usage rules, making the system self-explanatory.
Did it work?
Partially. Token adoption was strong, but engineers still weren't pulling from the system. They trusted their own implementations more. The problem wasn't the system's quality, it was trust and discoverability.
How might we make the design system the path of least resistance?

### Governance & adoption strategy

I embedded with the engineering team for two sprints to understand their workflow. The insight: engineers needed components that worked out-of-the-box, with clear migration guides and a low-friction contribution process so they felt ownership rather than obligation.

### Design Decisions

Living documentation
Storybook stories auto-generated from Figma specs, keeping design and code in sync without manual maintenance.
Contribution model
Any team member could propose new components via a lightweight RFC process, so the system grows with the product.
Migration tooling
Codemods and Figma plugins to automate legacy token replacement, removing friction from adoption.

## Outcomes

30%
reduction in development time
250+
components consolidated
5 yrs
maintained & growing

## Final Takeaways

A design system is a product, not a project
It needs maintenance, a roadmap, and a feedback loop. Systems that ship once and stagnate lose adoption to local workarounds within months.
Trust is the real adoption barrier
Engineers don't use systems they don't trust. Embedding with the team, shipping with them, and fixing their pain points earned credibility faster than documentation ever could.
Contribution beats control
Gatekeeping slows systems down and breeds resentment. Opening contribution with clear guidelines made the system a team asset rather than a design team constraint.

Page: https://www.ugopossenti.com/#/designsystem
Index: [the whole site](/agent.md)

