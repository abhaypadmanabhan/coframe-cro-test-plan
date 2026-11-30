# CRO test plan for https://abhaypadmanabhan.com/

## From Coframe (real scan, 2026-11-30)

- Score: **19/100** (Needs work), Based on detected signals; traffic unavailable
- Marketing analytics: 0/25 (Poor)
- A/B testing: 0/25 (Poor)
- Personalized recommendations: 0/25 (Poor)
- Hosting & CDN: 19/25 (Good)
- Gate: Full report is behind a reCAPTCHA checkbox (I'm not a robot) plus email. Not solved, not unlocked.

## Added by me (not from Coframe)

Ideas ranked by impact x confidence / effort (my 1-3 ratings). Assumed baseline 3.0%, detectable lift +50% relative: **2,518 visitors per arm** at 95% confidence, 80% power. A personal site will not reach that on one test, so run the top idea alone, or pool micro-conversions.

### 1. Elevate the terminal CTA prompt into a visually distinct sticky bar (score 9.0)

- Metric: cal.com booking opened / visitors
- Before: CTA is a one-line terminal hint at the bottom of the window.
- After: Pinned bar: 'Book a 15-min chat' with the cal.com link, visible on scroll.
- Effort: S

### 3. Strengthen the terminal CTA from passive question to active invitation (score 9.0)

- Metric: terminal command typed / visitors
- Before: 'try /work for my Orgo case studies' (passive hint).
- After: 'Type /work to see how I got a customer from 13 to <3 min' with the command pre-filled on click.
- Effort: S

### 4. Make the headline specificity work harder by naming the outcome (score 6.0)

- Metric: scroll past hero + case study opened
- Before: 'Forward deployed + applied AI engineer in San Francisco.'
- After: Lead with the outcome: 'I put AI agents into customer workflows. 13 -> <3 min on the first one.'
- Effort: S

### 6. Upgrade the primary headline to include a credibility signal (score 6.0)

- Metric: scroll past hero + cal.com click
- Before: Credibility (Orgo, YC F26) is in the second sentence.
- After: Credibility chip next to the name: 'Orgo (YC F26) · 8,089 contributions in 6 months'.
- Effort: S

### 8. Add micro-labels explaining the metric columns on case study rows (score 6.0)

- Metric: case study opened / visitors
- Before: Right-hand numbers (13 -> <3 min, 89.7, ~99%) have no unit label.
- After: Each number gets a short unit label (copy to be written from each case study; not guessed here).
- Effort: S

### 2. Reorder case studies to lead with the most emotionally resonant metric (score 4.0)

- Metric: case study opened / visitors
- Before: Rows 01-06 in current order; row 01 leads with 13 -> <3 min.
- After: Row with the largest relative change first (92 -> 0, 1,784 -> 117 ms), others unchanged.
- Effort: S

### 5. Interactive Terminal Command Palette (⌘K Modal) (score 2.0)

- Metric: palette opened / visitors, then page opened
- Before: cmd+K hint exists in the terminal footer.
- After: Visible 'cmd+K' button in the menu bar that opens a searchable list of /work, /projects, /contact.
- Effort: M

### 7. Case Study Preview Tooltip on Hover (score 2.0)

- Metric: case study opened / row hovers
- Before: Six rows, outcome number only.
- After: Hover card with Coframe's 2-3 sentence teaser (I write the copy).
- Effort: M

### 9. Metric Explainer Popover on Case Study Stats (score 1.0)

- Metric: popover opened, then case study opened
- Before: No explanation of what each number measures.
- After: Tap/hover popover that explains the metric and how it was measured.
- Effort: M

