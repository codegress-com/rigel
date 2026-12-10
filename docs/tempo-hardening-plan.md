# Tempo pilot follow-up

## Scope and order

1. **Prevent loss of task edits in Tempo.** Send only changed fields with their original values. Check preconditions inside the SQLite write transaction. Merge changes to different fields and reject conflicts on the same field with a clear message. Preserve stored records and retain compatibility with existing direct PATCH callers. Verify with two drafts over the real HTTP and SQLite boundary.
2. **Make verification coverage visible.** Record the commands actually invoked by generated build and lint targets and identify syntax checks and documentation presence checks. Bind the report to verification and reject a missing target receipt for newly configured projects. Report incomplete coverage for projects with older launchers or custom recipes. Keep scanner and test evidence separate.
3. **Require risk evidence and make review traceable.** Ask about persistence during specification. For declared writes, require distinct invalid-input and failed-write scenarios. For updates, also require a stale-update scenario. Review the committed entry point, owning rule, persistence boundary and named test for every requirement covered by the new contract. Keep older proposals and archive receipts usable.
4. **Bind cross-iteration regression.** Accept a product-level plan of named framework tests. Record each result through the existing scenario runner and include the plan and all results in regression and handoff evidence. Reject ad hoc replacement commands, missing results and stale evidence.
5. **Exercise a fresh catalog project.** Start in an empty directory with the existing dependency-free web profile. Exercise preflight, scaffold, Make and a real application endpoint. Keep a reproducible repository test. Record which checks ran and their actual scope.

Ship Rigel from a feature branch into main. This work builds on the committed workflow from PR #16. Local Tempo remains a separate pilot with independent history and evidence. The first-party Vite catalog profile and review authentication are separate proposals.
