# Architecture — Meme Coin Survival Index

## Storage: Single TreeMap Pattern

GenLayer only supports one TreeMap initialization per contract. All state uses prefixed string keys:

- "owner"      → contract deployer address
- "coin:PEPE"  → JSON assessment record for PEPE
- "coin:DOGE"  → JSON assessment record for DOGE

Keys are always uppercased via ticker.upper() for consistency.

## Execution Flow

update_survival_score() called
  │
  ├── Capture locals (t, url, twt) before nondet closure
  │
  └── def evaluate_meme_health() -> typing.Any:
          │
          ├── gl.nondet.web.render(url, mode="text")[:3000]
          │   each validator independently fetches live URL
          │
          ├── gl.nondet.exec_prompt(prompt)
          │   each validator runs LLM with same prompt + content
          │
          └── return json.loads(result)  ← parsed dict not string

  gl.eq_principle.strict_eq(evaluate_meme_health)
  → all 5 nodes must return identical dict
  → state committed only on full agreement

## Why Locals Must Be Captured

Variables referenced inside the nondet inner function must be captured as locals before the function is defined. Accessing self.state or method params directly inside the closure causes undefined behavior across validator nodes.

## Type Constraints

  Class annotations : TreeMap[K,V], u256, str, bool  (NOT int, float, dict, Address)
  Method parameters : str, u256, bool                 (NOT float, dict, Address)
  Write returns     : typing.Any
  View returns      : str, u256, bool                 (NOT dict, list)

## Score Thresholds (applied deterministically post-consensus)

  score >= 70  → Low risk   (Survivor)
  score 40-69  → Medium risk (Watch List)
  score < 40   → High risk  (REKT)

## No gl.block.timestamp

This field does not exist in GenLayer's SDK. Omit timestamps or store the caller address as a proxy.
