# Visual, Layout & Motion De-AI-ification Guide

Default AI-generated interfaces fail in recognizable ways: garish neon-purple/cyan gradients, gratuitous glassmorphism, zero breathing room, meaningless icons glued to every heading, and robotic spring/bounce animations—while forgetting real UI states.

---

## 1. Visual & Layout Anti-Patterns to Strip

| AI Cliché | Why It Looks Cheap | `/it` Correction |
| :--- | :--- | :--- |
| **Purple-Indigo-Cyan Neon Gradients** (`#6366f1` / `#8b5cf6` -> `#06b6d4` / `#ec4899`) | Instant tell of unedited template generation | Pick a restrained, domain-authentic palette: 1 neutral surface ramp + 1 deliberate accent + semantic status colors (`#10b981` / `#f59e0b` / `#ef4444`). |
| **Blur & Glow Everywhere** (`backdrop-filter: blur()` + heavy neon `box-shadow` on every card) | Visual mud, poor text contrast, GPU tax | Reserve translucency strictly for sticky headers or overlays; use crisp `1px` structural borders and subtle tonal elevation instead. |
| **Card & Icon Sprawl** | Every paragraph boxed inside a rounded card with a decorative badge | Use whitespace, clear typographic hierarchy (3 sizes max), and alignment grids instead of wrapping everything in boxes. |
| **Zero-Margin Wall-to-Wall Packing** | Everything jammed at `padding: 8px` | Give primary containers generous breathing room (`24–32px`) and enforce consistent `4px`/`8px` spacing multiples. |

---

## 2. Motion & Micro-Interaction Discipline

1. **Purposeful Physics Over Eye-Candy**:
   - Use crisp ease-out curves for entrances/state changes: `cubic-bezier(0.22, 1, 0.36, 1)` at `150–240ms`.
   - Avoid sluggish `600ms+` fades, infinite pulsing badges, or exaggerated bounce overshoot (`cubic-bezier(..., 1.56)`).
2. **State Continuity**:
   - Animate `transform` and `opacity` only (never `width`/`height`/`top`/`left` layout thrashing).
   - Provide subtle `:hover` and clear `:focus-visible` outlines (`2px solid` accent) for keyboard users.
3. **Accessibility**:
   - Always include `@media (prefers-reduced-motion: reduce)` disabling non-essential transitions and animations.

---

## 3. Mandatory Rough-Edge Finishing Checklist (Completing `/he`'s Build)

Before handing off to `/user`, verify every built screen/artifact handles:
- **Loading State**: Skeleton or calm inline progress—never a frozen blank screen or layout jump.
- **Empty State**: Clear single-line explanation + one primary action button.
- **Error State**: Plain-language failure reason + non-destructive recovery (Retry / Keep input).
- **Long Text / CJK / Overflow**: `word-break` / truncation / table horizontal scroll checked so real data never shatters the grid.
- **Responsive Breakpoint**: Verify clean layout at both desktop (`1280px`) and mobile (`390px`) widths with zero horizontal page overflow.
