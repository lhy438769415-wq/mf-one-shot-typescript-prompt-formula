#!/usr/bin/env python3
"""Write the One-Shot TypeScript Prompt Formula to /output/entry.txt.

Deterministic: the formula is a fixed string; running this program twice
produces byte-identical output.
"""

import os

FORMULA = (
    "ROLE: senior TypeScript engineer building [APP] for [TEAM]. RULES (non-negotiable): strict mode, no any, "
    "no as-casts, no non-null assertions; every async call has typed errors and a fallback; pure functions where possible; "
    "no dead code. Zero-bug means no unhandled rejection and no untyped boundary. BUILD: [STACK] + [FEATURES]; layout "
    "src/{routes,services,lib}, one responsibility per file, tests beside code. No TODO/FIXME left; anything untestable "
    "is not shipped. VERIFY (repeat until green, max 3 passes): 1) pnpm test (unit + "
    "integration, cover [CRITICAL_PATHS]); 2) pnpm build; 3) pnpm lint && tsc --noEmit. PROOF BEFORE SHIPPED: paste "
    "failing-then-passing test output, build log and lint log; list every file changed and every assumption; if any check "
    "still fails, say so and stop. VARIANTS: minimal (smoke tests only), full (add e2e). Parameters: [APP] [STACK] "
    "[FEATURES] [CRITICAL_PATHS]. Never claim done without the logs."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(FORMULA)


if __name__ == "__main__":
    main()
