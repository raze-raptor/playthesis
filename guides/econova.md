# Econova · Balance and economy

Draw the resource flow from creation to irreversible spend. Name owners of grants, costs, refunds, caps, trades and persistence. Reconcile opening balance + earned + transfers in − spend − transfers out = closing balance per currency. Verify retries cannot multiply a grant. Test a zero balance, cap boundary, two simultaneous clients, interruption between debit and grant and stale prices.

Run the optional example from the repository root.

```sh
python scripts/inspect_game.py economy examples/economy.json
python scripts/inspect_game.py economy examples/rebalanced.json
```

Each trial starts with a balance, pays a fixed action cost before receiving a uniform inclusive integer reward and stops if it cannot afford the next action. The target is measured without buying it. A trial can reach the target then later get stuck. A null median means nobody reached it. Compare matched seeds, multiple seeds, player profiles and alternative assumptions before recommending a change.

The sample changes only the new player's entry cost. Verify both affordability and remaining meaningful choice. A low-cost tier tied to account resets may encourage restarting. Check a recovery action and compare time to mastery. The model omits trading, churn, player adaptation and price feedback. It cannot forecast revenue or prove fairness. Use observed anonymised distributions where available. Keep paid shortcuts out of solutions to deliberate frustration.
