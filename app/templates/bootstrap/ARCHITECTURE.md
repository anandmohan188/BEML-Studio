# BEML Architecture

> Defines the organizational structure of the Body in White Engineering Master Library (BEML).

**Version:** 1.0.0

---

# Purpose

This document defines how information is organized inside the BEML repository.

Every document added to the repository should have a logical location and purpose. New content should be integrated into the existing structure rather than placed in arbitrary folders.

---

# Repository Structure

```
BEML/
│
├── core/
│   ├── PROJECT.md
│   ├── AI_CONTEXT.md
│   ├── ARCHITECTURE.md
│   └── CONSTITUTION.md
│
├── docs/
│   ├── specifications/
│   ├── architecture/
│   ├── standards/
│   └── decisions/
│
├── knowledge/
│   ├── fundamentals/
│   ├── design/
│   ├── manufacturing/
│   ├── materials/
│   ├── joining/
│   ├── vehicle_integration/
│   ├── regulations/
│   ├── calculations/
│   ├── validation/
│   ├── troubleshooting/
│   └── interview/
│
├── assets/
│   ├── images/
│   ├── diagrams/
│   ├── drawings/
│   └── references/
│
├── templates/
│
├── releases/
│
└── tools/
```

---

# Architectural Principles

## 1. Single Source of Truth

Each topic should have one authoritative document.

Duplicate information should be avoided.

---

## 2. Logical Organization

Documents are organized by subject, not by the date they were created.

---

## 3. Separation of Concerns

Repository responsibilities are separated:

- Core documents define the project.
- Knowledge documents contain engineering content.
- Templates support authoring.
- Assets store supporting media.
- Tools support automation.

---

## 4. Stable Core

The `core/` directory changes infrequently.

It contains the project's identity, governance, and foundational documentation.

---

## 5. Expandable Design

The repository is designed so that new engineering domains can be added without restructuring existing content.

---

# Relationship with BEML Studio

BEML Studio is a separate software project.

Its responsibility is to create, validate, and maintain documents for this repository.

The repository remains the permanent source of truth.

---

# Future Expansion

The architecture should support future additions such as:

- Engineering Knowledge Objects (EKOs)
- Publications
- Checklists
- Design Guides
- Training Material
- Engineering Calculators
- AI-assisted authoring

These additions should integrate into the existing architecture without disrupting established organization.

---

# Architecture Rule

When adding new content, prefer extending the existing structure over creating new top-level folders.

Consistency is more valuable than convenience.