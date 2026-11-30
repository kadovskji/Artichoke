# Artichoke 🕵️

A Telegram party game bot about guessing famous identities with yes/no questions. Each mode is inspired by a secret Cold War psychological program: [Project Artichoke](https://en.wikipedia.org/wiki/Project_Artichoke) and the [Stargate Project](https://en.wikipedia.org/wiki/Stargate_Project). English and Italian interface, per-group settings, statistics per group and per player.

## Game modes

An *identity* is a famous person or character (real or fictional, deity included) that has a Wikipedia page. Every move is either a question (`/ask`) or an attempt (`/try`). Send `/rules` to the bot to get the rules in private: if you are in a round, you receive only the rules of the mode you are playing.

### Moves per person

Computed automatically from the number of players (group admins can let the round creator choose among 5/7/10/15/20 in `/settings`):

| Players | Moves each |
|---|---|
| 2 | 25 |
| 3 | 15 |
| 4–6 | 10 |
| 7–8 | 7 |
| 9–15 | 5 |
| 16+ | 3 |

#
### 🧪 Artichoke (`artichokemode`, 2+ players)

| Role | Who | Goal |
|:---:|:---:|:---:|
| 🧠 **Patient K** | 1 player | Secretly picks the identity and answers the questions in public (Yes / No / Don't know / Rephrase) within 5 minutes each. Wins with the first researcher who guesses. |
| 🔬 **Researchers** | everyone else | Find K's identity. The first to guess wins with K; the other researchers lose. |
| 🧑‍🔬 **Dr. A** | 1 player, only with 5+ players | Knows the identity and must stay undercover: pretends to investigate and misleads the others (his attempts can never win). Writes his *predictions* (see below). Present in 50% of the rounds with 5+ players by default (never / 30% / 50% / 70% / always in `/settings`). |

**Dr. A's predictions.** As soon as K has chosen the identity, Dr. A receives it in private and writes the names he predicts the researchers will try **wrongly**: one name per researcher, at most 7 (people or characters with a Wikipedia page, different from the identity and from each other), one per message; `/undo` removes the last one. He has 25 seconds per name allowed. In every round where Dr. A may be present the round starts after the same wait, so the wait doesn't give him away. The bot announces in the group exactly how many seconds are left before the questions open, with reminders at 30 and 15 seconds.

To win, the researchers must try at least half of the names allowed, rounded up (3 names → 2, 4 → 2, 5 → 3, 6 → 3, 7 → 4). Writing fewer names only makes it harder. If Dr. A writes fewer than needed he can't win: he loses the role and becomes a researcher, everybody is told, K picks a new identity (the old one can't be reused) and there is no vote in that round. Only wrong attempts by researchers count, and each predicted name counts once.

**End of the round.** The round ends when a researcher guesses, when all researchers are out of moves, or after 10 minutes without activity.

**If a researcher guesses**, K and that researcher win together; everyone else (Dr. A too) loses.

**If nobody guesses:**
- if the researchers tried enough of Dr. A's names, **Dr. A wins alone**;
- otherwise everybody loses, unless the group admins enabled the **Dr. A vote** in `/settings` (off by default).

The bot always reveals Dr. A and his predictions at the end.

**The Dr. A vote (optional).** Everybody votes for 90 seconds to find out who Dr. A is. Secret ballot, no changes, no self-votes; the bot shows the current leader after each vote. The options are:
- every other player (if you suspect that player);
- *No Dr. A* (if you think there is no Dr. A).

To win the vote you must have voted for the right option (Dr. A, or *No Dr. A* if he isn't in the game), and the right option must get strictly more votes than any other, so ties don't count. Only the players who voted for it win; otherwise nobody wins.

#
### 🕵️ Stargate (`stargatemode`, 4+ players)

The creator picks 2, 3 or 4 teams. Teams are named at random among *Grill Flame*, *Center Lane*, *Sun Streak* and *Gondola Wish*. Everyone knows which teams are in play and their own team, but not their teammates.

| Teams | Minimum players (K and Agent Skip included) |
|---|---|
| 2 | 4 |
| 3 | 8 |
| 4 | 10 |

Besides Whistleblower K and Agent Skip, the researchers are split into teams of the **same size**: at least 2 per team (1 is enough with two teams). If the players can't be split evenly, the bot says which numbers of players work and the round does not start.

| Role | Who | Goal |
|:---:|:---:|:---:|
| 🔬 **Researchers** | in teams | Name the secret identity. The first team to do it wins together with K. |
| 🧠 **Whistleblower K** | 1 player, **secret** | Hides among the researchers and picks the only identity of the round. K answers every question with the **buttons under it** (or in private, a group setting): the buttons are the same under every question and the bot publishes the answer without saying who gave it. To blend in, K also asks questions like the researchers and can answer their own with *No*, *Don't know* or *Rephrase* (never *Yes*). K can make **one** fake attempt (always wrong; any other is ignored). *Tip:* answer *Don't know* to some valid questions too, and ask questions whose answer is *No*. K wins with the team that names the identity. |
| 🕶 **Agent Skip** | 1 player, **known to all** | Find out who Whistleblower K is by investigating the questions. |

- Everybody (K and Skip too) has the same number of moves, questions and attempts together. *Don't know* and *Rephrase* give the move back, for everyone.
- `/summary` doesn't show the teams.
- **Agent Skip's investigations:** under every question there is a 🔎 **Investigate** button that only Skip can press (also on old questions, until the round ends). If the question was asked by K, Skip wins **alone**. Otherwise only Skip learns, privately, that its author is not K: nobody else is told. Skip earns **one investigation every G questions**, where G is the number of players (Skip's own questions don't count), and **another one at once** for every wrong attempt (a researcher's or K's). Unused investigations **accumulate**, but Skip can make at most **3** per round. If Skip presses the button with none available, only Skip is told.
- **End of the round:** the round ends when a team names the identity, when all researchers are out of moves, or after 10 minutes without activity. If Skip has accumulated investigations, Skip has 60 seconds to use them (up to 3) before the result is announced.
- **Skip can also** ask questions, and try the identity **in private** with `/try <name>` (free, it spends no move; max 3 attempts, 30 seconds apart): if Skip guesses it, all the answers given so far are **reversed** (yes ↔ no) in `/summary` and in the group messages. Skip's attempts can never win the round.

**How to win:**

- The first team that names the identity wins together with K.
- Agent Skip wins **alone** (everyone else loses) by investigating a question of K, even in the last 60 seconds.
- If Skip has used all 3 investigations and nobody names the identity, Skip wins **alone**.
- If nobody names the identity and Skip still has investigations, nobody wins.


### 🎭 Special variants (optional)

By default all roles are drawn at random. If the group admins enable **Special modes** in `/settings` (off by default), after choosing the mode the creator of the round also picks a variant:

| Mode | Variant | What changes |
|:---:|:---:|:---:|
| 🧪 Artichoke | 🎲 Random | All roles are drawn at random (default) |
| 🧪 Artichoke | 🩺 Munchausen | Whoever started the round is automatically Patient K; the other roles are drawn at random |
| 🕵️ Stargate | 🎲 Random | All roles are drawn at random (default) |
| 🕵️ Stargate | 🌀 Psychosis | Whoever started the round is automatically Agent Skip; the other roles are drawn at random |

The variant is shown in the sign-up message and saved with the round. Nothing else changes in the rules.

## Common rules

- *Don't know* and *Rephrase* (an invitation to ask the question differently) don't cost the asker a move; a wrong attempt costs a move. Attempts are matched ignoring case, spaces, accents and punctuation, and through Wikipedia redirects (so "Dante" matches "Dante Alighieri").
- Identities are validated on Wikipedia and Wikidata: places, events, works, groups and real animals are refused, and so are disambiguation pages. Write the name as it appears on Wikipedia.
- If the bot is a group admin with the *Delete messages* permission, it removes messages that reveal the identity.
- **Notification for the next round**: `/nextgame` asks the bot to message you in private when the next round is created in the group and its sign-ups open (valid for 24 hours, even while another round is running). It does **not** sign you up: you still have to `/join`. Sending `/nextgame` again cancels it.
- **Joining late**: during a round (before the final vote or the last chance of Agent Skip) `/join` lets a new player in as a researcher. Moves: the average of the moves left to the current players (rounded, at least 1). In Stargate the newcomer joins the smallest team (kept secret). With 4 or fewer players at the start the Artichoke vote stays off, even if somebody joins later.
- **Pause**: `/hold <minutes>` freezes every timer of the round (max 10 minutes per pause, once per player, 30 minutes in total per round). `/ready` from any player resumes it early. Group admins can disable it or restrict it to admins in `/settings`.

## Commands

| Command | Description |
|---|---|
| `/start` | Run it once in a private chat with the bot, so it can message you |
| `/newgame` | Create a round: choose the mode (and the variant, teams and moves if the group allows it) |
| `/join` | Join the round; also while it is in progress (see *Joining late*) |
| `/nextgame` | Get a private notification when the next round opens in the group, without being signed up (send it again to cancel) |
| `/ready` | Start the round now (any joined player, if there are enough players); during a pause, resume the round |
| `/wait <minutes>` | Extend the sign-up window (max 10 per use, decimals allowed, e.g. `/wait 3.5`) |
| `/hold <minutes>` | Pause the round (see above) |
| `/ask <text>` | Ask a yes/no question (one at a time) |
| `/asknext <text>` | Queue a question: it is asked as soon as the current one is answered (one per player; alone, it removes yours). It costs a move only when it is asked; if you have none left by then, it is skipped |
| `/try <name>` | Try to name the identity (Agent Skip: in private chat) |
| `/summary` | Questions and answers so far, and moves left (no teams shown) |
| `/rules` | Receive the rules in private |
| `/stats` | Group statistics: top winners, most identities guessed, best player per mode, least caught Dr. A, Dr. A who predicted the most attempts, fastest solve, Skip wins |
| `/mystats` | Your statistics: wins per mode and per role, most played role, identities guessed, fastest solve, times caught and names predicted as Dr. A (this group, or all groups if used in private) |
| `/settings` | Group settings (group admins): see below |
| `/stop` | Cancel the round (its creator or a group admin) |
| `/admin` | **Bot owner only**, private chat only. Not shown in the command menu or in `/rules`: see below |

Sign-ups last 5 minutes. `/setlan` no longer exists: the language is now in `/settings`.

### Group settings (`/settings`)

| Setting | Options | Default |
|---|---|---|
| 🌐 Language | English / Italiano | English |
| ⏸ Allow breaks | Everyone / Admins only / Off | Everyone |
| 🎯 Attempts | Automatic / Chosen by the creator (5, 7, 10, 15, 20) | Automatic |
| 🧑‍🔬 Dr. A | Never / 30% / 50% / 70% / Always present (5+ players) | 50% |
| 🗳 Dr. A vote | Off / On (vote to unmask Dr. A when nobody guesses) | Off |
| 🧠 Stargate: K answers | In the group (buttons under the question) / In private | In the group |
| 🎭 Special modes | Off / On (enables the Munchausen and Psychosis variants) | Off |

### Bot administration (`/admin`)

Only the Telegram user IDs listed in the `ADMIN_ID` environment variable can use it, and only in a private chat with the bot (for anyone else the command does nothing). Find your ID with [@userinfobot](https://t.me/userinfobot). The panel is in Italian and has four buttons:

- **📢 Update**: you write an announcement in English and in Italian; after a preview it is sent to every group where the bot is present, in the language of each group.
- **🔁 Restart**: restarts the bot process (after confirmation; rounds in progress are lost). With `systemd` the service keeps running under the same unit. When the bot is back, the panel message changes to “✅ Bot riavviato.”
- **⬇️ Pull**: runs `git pull --ff-only` and `pip install -r requirements.txt` in the bot's folder and shows the result, with a shortcut to restart.
- **📜 Log**: the last 50 log lines of the past hour.

## Setup

Requirements: Python 3.10+ and a bot token from [@BotFather](https://t.me/BotFather) (`/newbot`).

```bash
git clone https://github.com/kadovskji/Artichoke.git
cd Artichoke
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

Set the variables and start the bot:

```bash
export BOT_TOKEN=your_token     # Windows: set BOT_TOKEN=your_token
export ADMIN_ID=123456789       # your Telegram user ID (optional, enables /admin)
python artichoke.py
```

In PyCharm, set `BOT_TOKEN` and `ADMIN_ID` in the *Environment variables* of the Run Configuration, with `artichoke.py` as the script.

> ⚠️ Never commit the token. If it leaks, revoke it from BotFather (`/mybots` → your bot → *API Token* → *Revoke*).

Then:

1. Every player opens a private chat with the bot and presses `/start`.
2. Add the bot to the group and make it an **admin** with the *Delete messages* permission (needed for the spoiler filter).
3. Someone writes `/newgame`.

### Configuration

| Variable | Default | Meaning |
|---|---|---|
| `BOT_TOKEN` | required | Telegram bot token |
| `ADMIN_ID` | empty | Comma-separated Telegram user IDs allowed to use `/admin` |
| `DB_FILE` | `artichoke.db` | SQLite database path |
| `LOG_FILE` | `artichoke.log` | Log file (rotating, 1 MB × 3 files) |
| `CONTACT_URL` | this repository | Contact URL put in the User-Agent of Wikipedia/Wikidata requests (Wikimedia asks for it): set it to your own repository or website |
| `REQUIRE_TAG` | empty | Comma-separated commands handled in groups only as `/command@BotName`, useful if another bot uses the same command (e.g. `summary,stats`) |

### Always-on hosting

The bot uses long polling, so it needs no domain or open ports. On a Linux server, a `systemd` unit keeps it running (the `.env` file holds `BOT_TOKEN=...` and `ADMIN_ID=...`; protect it with `chmod 600 .env`):

```ini
[Unit]
Description=Artichoke bot
After=network-online.target

[Service]
User=artichoke
WorkingDirectory=/home/artichoke/Artichoke
EnvironmentFile=/home/artichoke/Artichoke/.env
ExecStart=/home/artichoke/Artichoke/venv/bin/python artichoke.py
Restart=always
RestartSec=5

[Install]
WantedBy=multi-user.target
```

Run only one instance per token, otherwise Telegram reports a `Conflict` error.

To update the server by hand: `cd Artichoke && git pull && sudo systemctl restart artichoke` (or use `/admin` → Pull, Restart).

## Project structure

| File | Purpose |
|---|---|
| `artichoke.py` | Entry point: registers commands and handlers |
| `lobby.py` | `/newgame` (mode, teams, moves buttons), `/join`, `/ready`, `/wait`, `/stop` |
| `roles.py` | Role assignment, identity selection, start of play |
| `play.py` | Questions, attempts, Stargate points, Dr. A predictions and vote, `/hold`, `/summary`, round endings, spoiler filter |
| `settings.py` | `/settings` menu |
| `admin.py` | `/admin` panel (Update, Restart, Pull, Log) |
| `logs.py` | Log file setup and reader |
| `wiki.py` | Wikipedia / Wikidata validation and guess matching |
| `stats.py` | `/stats` and `/mystats` |
| `rules.py` | `/rules` |
| `db.py` | SQLite persistence |
| `game.py` | Game model, constants, timers and helpers |
| `i18n.py` | English and Italian strings |
| `check_identity.py` | Diagnostic tool: shows how a name is validated against Wikipedia and Wikidata |

## Troubleshooting

- **The bot says it couldn't verify an identity, or accepts anything** (even places): Wikipedia or Wikidata can't be reached from the server. Check the log with `sudo journalctl -u artichoke --no-pager | grep "check failed"`. A `403 Forbidden` usually means the User-Agent was refused: set `CONTACT_URL` to your own repository or website. Run `python check_identity.py "Roma"` to see exactly what the bot sees (the expected decision is REFUSE).
- **`Conflict: terminated by other getUpdates request`**: another copy of the bot is running with the same token. Stop it (PyCharm, another terminal or server).
- **`KeyError: 'BOT_TOKEN'`**: the token isn't set. Check the `.env` file (server) or the Run Configuration (PyCharm).
- **`/admin` does nothing**: `ADMIN_ID` is missing or wrong, or you are not writing in a private chat.
- **Pull fails with "not a git repository" or a merge error**: the bot's folder isn't a clone, or has local changes; fix it by hand over SSH.
- **`ModuleNotFoundError`**: a `.py` file is missing, or the dependencies aren't installed (`pip install -r requirements.txt`).

## Notes

- Rounds in progress live in memory: a restart cancels them (statistics are kept in the database). Rounds recorded with the old game modes are removed from the database at startup, because their rules were different.
- If Wikipedia or Wikidata can't be reached, an identity is accepted without validation so the game isn't blocked: the patient is warned in private and the reason is written in the log.
- The accepted Wikidata classes can be widened in `wiki.py` (`CHARACTER_CLASSES`, `CHARACTER_LABELS`).

## License

Released under the MIT License: see [LICENSE](LICENSE).
