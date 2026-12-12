# Chess AI Agent Tournament

A chess engine with a Pygame GUI in which different AI agents play each other, so classical search techniques can be compared head-to-head under the same conditions.

## Agents

| Agent | Technique |
|---|---|
| Random | Any legal move (baseline) |
| Greedy | One move ahead, material evaluation |
| Minimax | Depth-limited search without pruning |
| Alpha-Beta | Minimax with alpha-beta pruning |
| Negamax | Colour-symmetric alpha-beta |
| Quiescence | Extends capture sequences to avoid the horizon effect |
| Iterative Deepening | Repeated deepening within a time limit |
| Advanced Mode | Alpha-beta + quiescence + iterative deepening + MVV-LVA and killer-move ordering + transposition table |

The evaluation function combines material, piece-square tables, mobility and king safety.

## Results

In 16-game tournaments at depths 4 and 5, Advanced Mode at depth 5 went unbeaten. Depth 5 took about 18-30 s per move versus 3-5 s at depth 4. Switching from a hand-written rule engine to `python-chess` and running the search in a background thread fixed slow moves and GUI freezes.

## Running it

```bash
pip install -r requirements.txt
python main.py
```

## Team

Logic and Artificial Intelligence module, The British University in Egypt (2024-2025), Group 13: Ahmed Ali Abdallah, Hossam Rashad, Abdelrahman Almakhzangy, Seifeldin Tamer.
