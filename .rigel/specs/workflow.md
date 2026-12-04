# Rigel workflow

A user starts phases explicitly in an existing coding agent. The same project state supports different hosts. The initial workflow supports creating a repository through a catalog profile and preparing an existing repository for adoption.

A proposal describes requirements, testable scenarios, and the intended interface where applicable. The accepted version is fingerprinted before planning and implementation. An initial visual direction uses three comparable variants under one brand. Accepted behavior is maintained in .rigel/specs after explicit acceptance.

The application Makefile exposes doctor, installation, run, build, tests, documentation, vulnerability, and license actions. Verification and independent review use the same source revision. The first release handoff delivers an accepted source revision and build instructions. Deployment remains a manual action.

## Verification record

Verification executes the project Makefile and records the result against a committed application revision, the approved specification fingerprint, and the SHA-256 digest of its output. Review, acceptance, and handoff require a current passing verification record. Application edits, a different revision or approved specification, missing output, or a failed run require fresh verification. Project workflow notes and local reports may be updated without changing the application revision.
