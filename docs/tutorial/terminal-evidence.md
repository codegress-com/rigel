# Recorded terminal checks · Skutečné kontroly z terminálu

[English walkthrough](workbook.md) · [Český průchod](workbook-cs.md) · [Conversation](chat-log.md) · [Outputs](live-outputs.md)

These are selected excerpts from the actual commands used during the pilot. Commands are shortened in some excerpts. Angle brackets indicate placeholders and [pilot] replaces the local root. Multi-command entries show the exit code of the whole call.

Jde o výřezy skutečných příkazů z pilotu. Některé příkazy jsou zkrácené. Hodnoty ve špičatých závorkách fungují jako zástupné údaje, [pilot] označuje místní složku. U více příkazů uvádíme návratový kód celého volání.

## Current setup missing · Starší instalace

[Turn 1](chat-log.md#1) / exit 2

```text
$ rigel contract 2
rigel: error: argument command: invalid choice: 'contract', maybe you meant 'context'? (choose from 'profiles', 'guide', 'validate-catalog', 'doctor', 'self-check', 'init', 'onboard', 'status', 'check-docs', 'change', 'prepare', 'baseline', 'checkpoint', 'approval', 'readiness', 'preview-guide', 'context', 'present-acceptance', 'source-recovery', 'progress', 'visual', 'storage-check', 'verify', 'install-skills')
```

## Preview port blocked · Blokovaný port náhledu

[Turn 9](chat-log.md#9) / exit 2

```text
$ rigel visual project-direction render
Error: listen EPERM: operation not permitted 127.0.0.1
Rigel: Preview rendering failed. See the browser output and rerun after fixing it.
```

## Defer the concept · Odložení konceptu

[Turn 16](chat-log.md#16) / exit 0

```text
$ rigel visual project-direction deferred <reason>
Visual decision: deferred
```

## Approve the roadmap · Schválení roadmapy

[Turn 18](chat-log.md#18) / exit 0

```text
$ rigel roadmap --record <digest>
Roadmap: ca1dfc18df60a0457ddbd4df45c19fc8e4e2ef9e9dd4fd064ccafa8a7bb87342
```

## Approve the specification · Schválení specifikace

[Turn 23](chat-log.md#23) / exit 0

```text
$ rigel approval core-repair-flow --record <digest>
Recorded user-approved inputs: cfee518fdcaf2df253d73630e91b388627f43891cde9b49ef2cd27bdca212611
```

## Record the plan · Zápis plánu

[Turn 24](chat-log.md#24) / exit 0

```text
$ rigel checkpoint core-repair-flow plan --record
Current plan checkpoint: .rigel/changes/core-repair-flow/plan.json
```

## Stale scenario evidence · Zastaralé důkazy scénářů

[Turn 40](chat-log.md#40) / exit 2

```text
$ rigel verify core-repair-flow --check
Rigel: Finish /rgx-verify core-repair-flow first. Refresh the passing executable evidence for S1.
Current implement checkpoint: .rigel/changes/core-repair-flow/implement.json
Current implement checkpoint: .rigel/changes/core-repair-flow/implement.json
```

## Repeat the iteration scenarios · Opakování scénářů iterace

[Turn 40](chat-log.md#40) / exit 0

```text
$ rigel scenario-run core-repair-flow S1 (repeated through S8)
S1: pass ([pilot]/rigel-run/repair-desk/.rigel/changes/core-repair-flow/scenario-results/S1.log)
S2: pass ([pilot]/rigel-run/repair-desk/.rigel/changes/core-repair-flow/scenario-results/S2.log)
S3: pass ([pilot]/rigel-run/repair-desk/.rigel/changes/core-repair-flow/scenario-results/S3.log)
S4: pass ([pilot]/rigel-run/repair-desk/.rigel/changes/core-repair-flow/scenario-results/S4.log)
S5: pass ([pilot]/rigel-run/repair-desk/.rigel/changes/core-repair-flow/scenario-results/S5.log)
S6: pass ([pilot]/rigel-run/repair-desk/.rigel/changes/core-repair-flow/scenario-results/S6.log)
S7: pass ([pilot]/rigel-run/repair-desk/.rigel/changes/core-repair-flow/scenario-results/S7.log)
S8: pass ([pilot]/rigel-run/repair-desk/.rigel/changes/core-repair-flow/scenario-results/S8.log)
```

## Review record rejected · Odmítnutý záznam kontroly

[Turn 41](chat-log.md#41) / exit 2

```text
$ rigel checkpoint core-repair-flow review --record
Rigel: Record Revision with current value '31ec86b076ff68f1fefe0f9f249c89551f5cbe23'.
```

## Review finally recorded · Úspěšný zápis kontroly

[Turn 43](chat-log.md#43) / exit 0

```text
$ rigel checkpoint core-repair-flow review --record and corresponding --check
Current review checkpoint: .rigel/changes/core-repair-flow/review.json
Current review checkpoint: .rigel/changes/core-repair-flow/review.json
record_code=0 check_code=0
```

## Record iteration acceptance · Zápis převzetí iterace

[Turn 45](chat-log.md#45) / exit 0

```text
$ rigel checkpoint core-repair-flow accept --record and corresponding --check
Current accept checkpoint: .rigel/changes/core-repair-flow/accept.json
Current accept checkpoint: .rigel/changes/core-repair-flow/accept.json
record_code=0 check_code=0
```

## Archive attachment rejected · Odmítnutá příloha archivu

[Turn 46](chat-log.md#46) / exit 2

```text
$ rigel archive core-repair-flow --doc README.md --doc docs/operations.md
Rigel: Use a regular project documentation file under docs/: README.md.
```

## Archive the iteration · Archivace iterace

[Turn 46](chat-log.md#46) / exit 0

```text
$ rigel archive core-repair-flow --doc docs/operations.md
Archived: core-repair-flow at 31ec86b076ff68f1fefe0f9f249c89551f5cbe23
Next: /rgx-regression
```

## Product regression scenarios · Scénáře regrese produktu

[Turn 47](chat-log.md#47) / exit 0

```text
$ rigel scenario-run _product core-repair-flow/S1 (repeated through S8)
core-repair-flow/S1: pass ([pilot]/rigel-run/repair-desk/.rigel/product/scenario-results/core-repair-flow/S1.log)
core-repair-flow/S2: pass ([pilot]/rigel-run/repair-desk/.rigel/product/scenario-results/core-repair-flow/S2.log)
core-repair-flow/S3: pass ([pilot]/rigel-run/repair-desk/.rigel/product/scenario-results/core-repair-flow/S3.log)
core-repair-flow/S4: pass ([pilot]/rigel-run/repair-desk/.rigel/product/scenario-results/core-repair-flow/S4.log)
core-repair-flow/S5: pass ([pilot]/rigel-run/repair-desk/.rigel/product/scenario-results/core-repair-flow/S5.log)
core-repair-flow/S6: pass ([pilot]/rigel-run/repair-desk/.rigel/product/scenario-results/core-repair-flow/S6.log)
core-repair-flow/S7: pass ([pilot]/rigel-run/repair-desk/.rigel/product/scenario-results/core-repair-flow/S7.log)
core-repair-flow/S8: pass ([pilot]/rigel-run/repair-desk/.rigel/product/scenario-results/core-repair-flow/S8.log)
```

## Handoff check before approval · Kontrola před potvrzením předání

[Turn 48](chat-log.md#48) / exit 2

```text
$ rigel product-handoff --check
Rigel: Present the current product evidence and record explicit final acceptance.
```

## Record and verify handoff · Zápis a ověření předání

[Turn 49](chat-log.md#49) / exit 0

```text
$ rigel product-handoff --record <digest>, --check, rigel status
Revision: 31ec86b076ff68f1fefe0f9f249c89551f5cbe23
Presentation: 22c4a671209751c44a71f9cfa5fc6be3ca66070bd29ceb1d915b4945a73414f2
Product accepted and handed off.
record_code=0 check_code=0 status_code=0
```
