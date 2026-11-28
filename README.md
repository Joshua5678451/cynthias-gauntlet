# Cynthia's Gauntlet — Gen 4 Battle Policy & Team

A Python battle policy (`policy.py`) and 40-point Generation 4 non-legendary team (`team.json`) built for **Cynthia's Gauntlet**, achieving **91.2%–91.6%** across 1,000-seed evaluations with fast turn completion and zero baseline fallbacks.

## Team Composition (`team.json` — 40 / 40 Points)

- **Weavile (Lead — 9 pts):** Fast physical attacker (`ice-punch`, `night-slash`, `brick-break`, `quick-attack`) for early knockouts and priority cleanup.
- **Garchomp (11 pts):** Physical wallbreaker (`earthquake`, `dragon-claw`, `flamethrower`, `stone-edge`) providing broad offensive coverage.
- **Starmie (9 pts):** Fast special sweeper (`surf`, `thunderbolt`, `ice-beam`, `psychic`) covering Water, Ground, Flying, and Dragon matchups.
- **Staraptor (8 pts):** Pivoting attacker (`brave-bird`, `heat-wave`, `aerial-ace`, `quick-attack`) bringing Ground/Ghost immunity and strong burst damage.
- **Swinub (2 pts):** Low-cost priority and coverage option (`ice-shard`, `earthquake`, `ice-beam`, `body-slam`).
- **Ralts (1 pt):** Budget slot (`psychic`, `shadow-ball`, `thunderbolt`, `shadow-sneak`) completing the 40-point allocation.

## Policy Design (`policy.py`)

`choose_move(state)` is self-contained and always returns a valid `move`, `switch`, or `struggle` action with defensive fallback handling:

- **Adaptive Boss-Mode Detection:** Checks observed non-crit damage in `battle_history` to distinguish standard damage scaling (`1.0x`) from boss-scaled rounds (`0.85x` outgoing / `1.15x` incoming).
- **Damage & Tempo Scoring:** Factors in STAB, type effectiveness, stat stages, speed order, move priority, accuracy, and recoil trade-offs (`brave-bird`).
- **Pivots & Replacements:** Evaluates switches and faint replacements by KO potential, speed advantage, incoming threat survival, and preserving stronger attackers over low-cost budget slots.

## Usage

- **Web Simulator:** Launch the UI server (`python -m ui.server`), load `team.json` and `policy.py`, and run batch evaluations.
- **CLI Benchmark:** Run `python run_1000_eval.py` if using the local evaluation script.
