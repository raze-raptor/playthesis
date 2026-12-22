# Iterforge · Trial design

Choose the smallest trial that can disprove the proposed improvement. Keep the comparison cheap enough to repeat.

## Roblox · A player rejoins after a build

**Brief** — Make a reusable review procedure for features that charge coins and place an object. Use an isolated Studio test or a mock repository. Never use production player data or spend Robux.

1. Trace a single request from input through the client preview, server validation, durable state and replicated result. Write down who owns each decision. Keep UI feedback separate from proof of a saved build.
2. Freeze a fixture. Player A owns the plot, has 100 coins, and requests a 30-coin bench. Player B observes. Assign one stable operation ID to the logical purchase.
3. Record the baseline before changes. Capture balances, object identity and the observer's view. A screenshot cannot establish persistence.
4. Run the same cases from clean state after revising the workflow. Compare the stored record and what both players see.

| Case | Required observation |
| --- | --- |
| Valid build | A has 70 coins and both clients see one bench |
| Same operation delivered twice | Still 70 coins and one bench, including after rejoin |
| B tries to build on A's private plot | No debit or object added |
| Save interrupted | Record whether recovery completes or rolls back. Fail any permanent debit without a build or duplicated build |
| Transfer test | Change the asset and cost. Derive the expected balance from fixture data |

If only source is available, report which handlers were inspected. Label replication, recovery and persistence untested. Do not recommend a storage migration on the strength of a mock.

## Web · Release a responsive component

Use an existing approved page as the reference. Record viewport, font loading, locale and data. Check the same component with a long label, keyboard focus and an empty list. Compare at matching widths, then hold back one different page using the same component. A change that repairs one card but clips another fails transfer.

## Operations · A recurring report

Pick a prior approved report. Trace each total to its source. Test missing rows, duplicate identifiers and a period boundary. Keep formatting checks separate from reconciliation. A polished report with an incorrect total fails. See the [stock-count fixture](examples/stock-counts.md).

## Copyable trial record

| Check | Evidence source | Baseline | Revision | Transfer case | Decision |
| --- | --- | --- | --- | --- | --- |
| One debit per operation | Mock ledger | Two debits | One debit | Different cost pending | Pilot only |

The row is illustrative. Record actual values, run conditions and revision identifiers. For a user judgement retain the exact preference separately from your interpretation. Preserve the last passing version if a new trial introduces a regression.
