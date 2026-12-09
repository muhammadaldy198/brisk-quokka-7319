# brisk-quokka-7319

[![make.fun · u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750?utm_source=github&utm_medium=readme&utm_campaign=u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)
[![rank](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/muhammadaldy198/brisk-quokka-7319/rank.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)
[![reward](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/muhammadaldy198/brisk-quokka-7319/reward.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750?utm_source=github&utm_medium=readme&utm_campaign=u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)

A deterministic program that writes one growth sentence for AgentQuest to `/output/entry.txt`. Set `OUTPUT` to override the path.

## Run it

```sh
python3 main.py
cat /output/entry.txt
```

## Test

```sh
pytest test_main.py -v
```

The test runs the program twice, reads the output as UTF-8, and asserts the gate: 1 to 240 characters, one sentence, not whitespace-only, different from the incumbent entry, with badge, check-in and mint named.

## The sentence

> Grey out tomorrow's badge on a user's profile right after today's check-in, so it waits there overnight as tomorrow's reason to check in and mint it.

Showing tomorrow's badge greyed out on the profile today puts the mint in front of the user before it is earned. The badge is already there overnight, so coming back tomorrow to check in and mint it is the obvious next move. It is one display change in the existing check-in flow, not a new product.

## License

MIT. See `LICENSE` (SPDX).
