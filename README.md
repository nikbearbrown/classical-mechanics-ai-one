# Classical Mechanics (AI Plus One)

## About the book

An integrator preserves an invariant and still draws the wrong orbit. A moving constraint preserves a reduced Hamiltonian while changing a bead's mechanical energy. This compact rough draft is for students who have completed introductory calculus-based mechanics and ordinary differential equations and want to distinguish those two failures of intuition. You will choose generalized coordinates, derive equations of motion two ways, inspect phase-space errors, and explain which conservation law applies. This is an advanced methods thread, not another introductory physics survey or a reviewed edition.

## Start reading

Begin with [Count the freedoms before writing equations](chapters/01-count-the-freedoms.md), use the [chapter index](chapters/README.md), or discover the [dynamics dossier](practice/dynamics-dossier.md). Markdown is the reading edition; there is no separate web or download edition.

## Chapter guide

### Part I: Formulate a constrained system

1. [Count the freedoms before writing equations](chapters/01-count-the-freedoms.md): Map independent coordinates to positions and velocities.
2. [Vary the action and check the force](chapters/02-vary-the-action.md): Derive the driven-hoop equation with a variational and a force projection check.

### Part II: Interpret invariants and phase space

3. [Reduce a central force](chapters/03-reduce-a-central-force.md): Use angular momentum to obtain a radial effective potential.
4. [Compare numerical orbits in phase space](chapters/04-compare-numerical-orbits.md): Separate drift, phase error, and modified-energy preservation.
5. [Name the energy your model conserves](chapters/05-name-the-energy.md): Explain why an ideal drive can supply work to a constrained bead.

## How to teach or study it

Start with the configuration and assumptions, predict the invariant and derive the equation, then compare the [offline replay](lab/README.md) with an exact solution. End with the [dossier](practice/dynamics-dossier.md), using the driven hoop as a transfer from a closed to an open subsystem. This is a proposed sequence, not an adopted syllabus. The [planning blueprint](https://github.com/nikbearbrown/ai-plus-one-paper/blob/706d667522366dd12111ff55ed384d8e40ae9f34/book-queue/editorial-blueprints/86-classical-mechanics-ai-one.md) describes the advanced course scope.

## What's in this repo

| Resource | Link | Coverage | Status |
| --- | --- | --- | --- |
| Chapters | [Index](chapters/README.md) | 5 chapters in 2 parts | Compact rough draft |
| Exercises and assessment | [Practice](practice/README.md) | Chapter prompts and one dynamics dossier | Open practice |
| Answer key | [Worked checks](practice/worked-checks.md) | Central oscillator, unstable step, and driven hoop | Draft, open |
| Figures | [Coordinate and velocity description](chapters/01-count-the-freedoms.md#the-hoop-geometry) | Text geometry and worked tables | Draft Markdown |
| Code and data | [Replay](lab/README.md) | 1 Python script with synthetic benchmark parameters | Executed offline |
| Slides, videos, packaged quizzes, exports | — | — | Not found |

## Credits, license, and corrections

Original AI-assisted material derived for this draft. No prior manuscript text, diagrams, data or history was imported. No reuse license is supplied. [Report a correction](https://github.com/nikbearbrown/classical-mechanics-ai-one/issues) with the assumption, equation and reproducible check.
