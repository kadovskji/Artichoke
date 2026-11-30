"""User-facing strings (English / Italian) and language helpers."""

DEFAULT_LANG = "en"
LANGUAGES = ("en", "it")


def T(lang: str, key: str, **kw) -> str:
    """Return the string `key` in `lang` (falls back to English)."""
    entry = STRINGS[key]
    text = entry.get(lang) or entry[DEFAULT_LANG]
    return text.format(**kw) if kw else text


STRINGS: dict[str, dict[str, str]] = {
    # ------------------------------------------------------------ lobby
    "start_private": {
        "en": "Great, I can now message you privately. Go back to the group and use /join (or /newgame to create a round).",
        "it": "Perfetto, ora posso scriverti in privato. Torna nel gruppo e usa /join (o /newgame per creare un round).",
    },
    "start_group": {"en": "To play, use /newgame in this group.", "it": "Per giocare usa /newgame in questo gruppo."},
    "group_only": {"en": "Use this command in a group.", "it": "Usa questo comando in un gruppo."},
    "game_exists": {"en": "There is already a round in this group.", "it": "C'è già un round in questo gruppo."},
    "already_in_game": {"en": "You are already in an active round.", "it": "Sei già in un round attivo."},
    "need_start": {
        "en": "{name}, please activate the bot in private first, then try again.",
        "it": "{name}, prima attiva il bot in privato, poi riprova.",
    },
    "btn_activate": {"en": "Activate Artichoke", "it": "Attiva Artichoke"},
    "mode_artichoke": {"en": "Artichoke", "it": "Artichoke"},
    "mode_stargate": {"en": "Stargate", "it": "Stargate"},
    "btn_artichoke": {"en": "🧪 Artichoke", "it": "🧪 Artichoke"},
    "btn_stargate": {"en": "🕵️ Stargate", "it": "🕵️ Stargate"},
    "pick_mode": {
        "en": "🎲 {name}, choose a game mode:\n\n🧪 Artichoke (2+ players): Patient K is an amnesiac who knows a secret identity but cannot say it. The researchers must find it with yes/no questions. With 5+ players a mad scientist, Dr. A, may be hiding among them.\n\n🕵️ Stargate (4+ players): teams of researchers race to identify a secret identity, while the Whistleblower K hides among them. Agent Skip, known to all, must find out who K is and arrest them.",
        "it": "🎲 {name}, scegli la modalità di gioco:\n\n🧪 Artichoke (2+ giocatori): il Paziente K è un amnesico che conosce un'identità segreta ma non può dirla. I ricercatori devono scoprirla con domande sì/no. Con 5+ giocatori uno scienziato pazzo, il Dr. A, può nascondersi tra loro.\n\n🕵️ Stargate (4+ giocatori): squadre di ricercatori in gara per scoprire un'identità segreta, mentre il Whistleblower K si nasconde tra loro. L'agente Skip, noto a tutti, deve scoprire chi è K e arrestarlo.",
    },
    "pick_teams": {
        "en": "🕵️ Stargate: how many teams? Minimum players (K and Agent Skip included): 2 teams → 4, 3 teams → 8, 4 teams → 10.",
        "it": "🕵️ Stargate: quante squadre? Giocatori minimi (K e l'agente Skip compresi): 2 squadre → 4, 3 squadre → 8, 4 squadre → 10.",
    },
    "pick_moves": {
        "en": "{mode}: how many moves (questions + attempts) does each person get?",
        "it": "{mode}: quante mosse (domande + tentativi) ha ogni persona?",
    },
    "config_expired": {"en": "⌛ No choice made: round cancelled.", "it": "⌛ Nessuna scelta: round annullato."},
    "only_creator": {
        "en": "Only the player who created the round can choose.",
        "it": "Solo chi ha creato il round può scegliere.",
    },
    "stale": {"en": "This choice is no longer valid.", "it": "Scelta non più valida."},
    "moves_auto": {"en": "automatic", "it": "automatiche"},
    "variant_munchausen": {
        "en": "Munchausen",
        "it": "Munchausen",
    },
    "variant_psychosis": {
        "en": "Psychosis",
        "it": "Psychosis",
    },
    "btn_variant_random": {
        "en": "🎲 Random",
        "it": "🎲 Casuale",
    },
    "btn_variant_munchausen": {
        "en": "🩺 Munchausen",
        "it": "🩺 Munchausen",
    },
    "btn_variant_psychosis": {
        "en": "🌀 Psychosis",
        "it": "🌀 Psychosis",
    },
    "pick_variant_artichokemode": {
        "en": "🧪 Artichoke: choose the variant.\n\n🎲 Random: all roles are drawn at random.\n🩺 Munchausen: whoever started the round is automatically Patient K.",
        "it": "🧪 Artichoke: scegli la variante.\n\n🎲 Casuale: tutti i ruoli sono estratti a caso.\n🩺 Munchausen: chi ha avviato il round è automaticamente il Paziente K.",
    },
    "pick_variant_stargatemode": {
        "en": "🕵️ Stargate: choose the variant.\n\n🎲 Random: all roles are drawn at random.\n🌀 Psychosis: whoever started the round is automatically Agent Skip.",
        "it": "🕵️ Stargate: scegli la variante.\n\n🎲 Casuale: tutti i ruoli sono estratti a caso.\n🌀 Psychosis: chi ha avviato il round è automaticamente l'agente Skip.",
    },
    "teams_n": {"en": "{n} teams", "it": "{n} squadre"},
    "lobby_text": {
        "en": (
            "🎲 {creator} created a round: {mode}.\n"
            "Moves per person: {moves}. Minimum players: {min}.\n"
            "/join to enter · /ready to start now · /wait <minutes> to extend sign-ups (max 10). "
            "Sign-ups close in 5 minutes."
        ),
        "it": (
            "🎲 {creator} ha creato un round: {mode}.\n"
            "Mosse a testa: {moves}. Giocatori minimi: {min}.\n"
            "/join per entrare · /ready per partire subito · /wait <minuti> per prolungare le iscrizioni "
            "(max 10). Le iscrizioni chiudono tra 5 minuti."
        ),
    },
    "lobby_none": {"en": "There is no round waiting for players.", "it": "Nessun round in attesa di giocatori."},
    "join_wait_config": {
        "en": "Wait until the creator has finished choosing the options.",
        "it": "Aspetta che chi ha creato il round finisca di scegliere le opzioni.",
    },
    "join_already": {"en": "You are already in.", "it": "Sei già dentro."},
    "joined_late": {
        "en": "🆕 {name} joined the round as a researcher with {moves} moves ({n} players).",
        "it": "🆕 {name} si è unito al round come ricercatore con {moves} mosse ({n} giocatori).",
    },
    "join_late_closed": {
        "en": "The round is about to end: you can't join now.",
        "it": "Il round sta per finire: non puoi più unirti.",
    },
    "join_late_dm": {
        "en": "⚠️ {name}, I can't message you in private: press /start in my private chat and try /join again.",
        "it": "⚠️ {name}, non riesco a scriverti in privato: premi /start nella mia chat privata e riprova /join.",
    },
    "join_other": {"en": "You are already in an active round elsewhere.", "it": "Hai già un round attivo altrove."},
    "joined": {"en": "✅ {name} joined ({n} players).", "it": "✅ {name} si è unito ({n} giocatori)."},
    "nextgame_on": {
        "en": "🔔 {name}, I'll message you in private when the next round opens in this group (you'll still need to /join). Send /nextgame again to cancel. (Valid for {hours} hours.)",
        "it": "🔔 {name}, ti scriverò in privato quando si aprirà il prossimo round in questo gruppo (dovrai comunque fare /join). Rimanda /nextgame per annullare. (Valido per {hours} ore.)",
    },
    "nextgame_off": {
        "en": "↩️ {name}, the notification for the next round is cancelled.",
        "it": "↩️ {name}, l'avviso per il prossimo round è annullato.",
    },
    "nextgame_lobby_open": {
        "en": "A round is already waiting for players: use /join.",
        "it": "C'è già un round in attesa di giocatori: usa /join.",
    },
    "nextgame_dm": {
        "en": "🔔 A new round of {mode} is opening in “{chat}”! Sign-ups last {minutes} minutes: go to the group and send /join.",
        "it": "🔔 Sta aprendo un nuovo round di {mode} in «{chat}»! Le iscrizioni durano {minutes} minuti: vai nel gruppo e scrivi /join.",
    },
    "only_players": {
        "en": "Only players who joined can use this command.",
        "it": "Solo i giocatori iscritti possono usare questo comando.",
    },
    "ready_need": {
        "en": "At least {min} players are needed ({n} joined so far).",
        "it": "Servono almeno {min} giocatori (finora {n}).",
    },
    "ready_layout": {
        "en": "With {teams} teams the teams must be even: {n} players don't work. Valid numbers: {list}.",
        "it": "Con {teams} squadre le squadre devono essere uguali: {n} giocatori non vanno bene. Numeri validi: {list}.",
    },
    "wait_usage": {
        "en": "Usage: /wait <minutes> (max 10, decimals allowed, e.g. /wait 3.5)",
        "it": "Uso: /wait <minuti> (max 10, anche decimali, es. /wait 3.5)",
    },
    "wait_max": {"en": "The maximum is 10 minutes per use.", "it": "Il massimo è 10 minuti per volta."},
    "wait_ok": {
        "en": "⏳ Sign-ups extended by {added}. Time left: {left}.",
        "it": "⏳ Iscrizioni prolungate di {added}. Tempo rimasto: {left}.",
    },
    "not_enough": {
        "en": "Not enough players: round cancelled. (Tip: /wait extends the sign-ups.)",
        "it": "Giocatori insufficienti: round annullato. (Suggerimento: /wait prolunga le iscrizioni.)",
    },
    "bad_layout": {
        "en": "The players can't be split into even teams: round cancelled. Valid numbers of players: {list}.",
        "it": "I giocatori non si dividono in squadre uguali: round annullato. Numeri di giocatori validi: {list}.",
    },
    "stop_denied": {
        "en": "Only the creator or a group admin can stop the round.",
        "it": "Solo chi ha creato il round o un admin può fermarlo.",
    },
    "stopped": {"en": "🛑 Round cancelled.", "it": "🛑 Round annullato."},

    # ------------------------------------------------------------ settings
    "settings_title": {"en": "⚙️ Group settings", "it": "⚙️ Impostazioni del gruppo"},
    "settings_admin": {
        "en": "Only group admins can change the settings.",
        "it": "Solo gli admin del gruppo possono cambiare le impostazioni.",
    },
    "settings_saved": {"en": "Saved.", "it": "Salvato."},
    "btn_back": {"en": "⬅️ Back", "it": "⬅️ Indietro"},
    "set_lang": {"en": "🌐 Language", "it": "🌐 Lingua"},
    "set_breaks": {"en": "⏸ Allow breaks", "it": "⏸ Consenti pause"},
    "set_attempts": {"en": "🎯 Attempts", "it": "🎯 Tentativi"},
    "set_dra": {"en": "🧑‍🔬 Dr. A", "it": "🧑‍🔬 Dr. A"},
    "set_dravote": {
        "en": "🗳 Dr. A vote",
        "it": "🗳 Voto su Dr. A",
    },
    "set_dravote_off": {
        "en": "Off",
        "it": "Disattivato",
    },
    "set_dravote_on": {
        "en": "On",
        "it": "Attivato",
    },
    "set_variants": {
        "en": "🎭 Special modes",
        "it": "🎭 Modalità speciali",
    },
    "set_variants_off": {
        "en": "Off",
        "it": "Disattivate",
    },
    "set_variants_on": {
        "en": "On",
        "it": "Attivate",
    },
    "set_lang_en": {"en": "English", "it": "English"},
    "set_lang_it": {"en": "Italiano", "it": "Italiano"},
    "set_breaks_on": {"en": "Everyone", "it": "Tutti"},
    "set_breaks_admins": {"en": "Admins only", "it": "Solo admin"},
    "set_breaks_off": {"en": "Off", "it": "Disattivate"},
    "set_attempts_auto": {"en": "Automatic", "it": "Automatici"},
    "set_attempts_creator": {"en": "Chosen by the creator", "it": "Scelti da chi crea il round"},
    "set_dra_always": {
        "en": "Always present",
        "it": "Sempre presente",
    },
    "set_dra_never": {
        "en": "Never present",
        "it": "Mai presente",
    },
    "set_dra_30": {
        "en": "Present in 30% of the rounds",
        "it": "Presente nel 30% dei round",
    },
    "set_dra_50": {
        "en": "Present in 50% of the rounds",
        "it": "Presente nel 50% dei round",
    },
    "set_dra_70": {
        "en": "Present in 70% of the rounds",
        "it": "Presente nel 70% dei round",
    },
    "settings_sub_lang": {"en": "Choose the language of the group.", "it": "Scegli la lingua del gruppo."},
    "settings_sub_variants": {
        "en": "Lets the round creator pick a variant with a fixed role instead of random roles: Munchausen (Artichoke) and Psychosis (Stargate).",
        "it": "Permette a chi crea il round di scegliere una variante con ruolo fisso invece dei ruoli casuali: Munchausen (Artichoke) e Psychosis (Stargate).",
    },
    "settings_sub_breaks": {
        "en": "Who can use /hold to pause a round.",
        "it": "Chi può usare /hold per mettere in pausa un round.",
    },
    "settings_sub_attempts": {
        "en": "Moves per person: computed from the number of players, or chosen (5/7/10/15/20) by the round creator.",
        "it": "Mosse a testa: calcolate in base ai giocatori, oppure scelte (5/7/10/15/20) da chi crea il round.",
    },
    "settings_sub_dra": {
        "en": "In Artichoke rounds with 5+ players: how often Dr. A is in the round (never, 30%, 50%, 70% or always).",
        "it": "Nei round Artichoke con 5+ giocatori: quanto spesso il Dr. A è presente nel round (mai, 30%, 50%, 70% o sempre).",
    },
    "settings_sub_dravote": {
        "en": "If nobody guesses the identity and Dr. A hasn't won with his predictions, everybody votes to unmask Dr. A (or “No Dr. A”). Only in rounds where Dr. A may be present. Off by default: without the vote, everybody just loses.",
        "it": "Se nessuno indovina l'identità e il Dr. A non ha vinto con le sue previsioni, tutti votano per smascherarlo (oppure «Nessun Dr. A»). Solo nei round in cui il Dr. A può essere presente. Disattivato di default: senza il voto, perdono tutti.",
    },

    # ------------------------------------------------------------ round setup
    "dm_failed": {
        "en": "I can't message {name} privately. Round cancelled: everyone must press /start in my private chat.",
        "it": "Non riesco a scrivere in privato a {name}. Round annullato: ognuno deve premere /start nella mia chat privata.",
    },
    "dm_failed_s": {
        "en": "I can't message one of the players privately. Round cancelled: everyone must press /start in my private chat.",
        "it": "Non riesco a scrivere in privato a uno dei giocatori. Round annullato: ognuno deve premere /start nella mia chat privata.",
    },
    "dm_warn": {
        "en": "⚠️ I couldn't message: {names}. They must press /start in my private chat.",
        "it": "⚠️ Non sono riuscito a scrivere a: {names}. Devono premere /start nella mia chat privata.",
    },
    "announce_artichoke": {
        "en": (
            "🧪 Artichoke starts with {n} players!\n"
            "🧠 Patient K: {k}\n"
            "🔬 Everyone else is a researcher: find K's secret identity with yes/no questions.\n"
            "⏱ Moves per person: {moves}{extra}"
        ),
        "it": (
            "🧪 Artichoke parte con {n} giocatori!\n"
            "🧠 Paziente K: {k}\n"
            "🔬 Tutti gli altri sono ricercatori: scoprite l'identità segreta di K con domande sì/no.\n"
            "⏱ Mosse a testa: {moves}{extra}"
        ),
    },
    "announce_artichoke_vote": {
        "en": "\n⚠️ Someone may be hiding among the researchers… if nobody guesses, you will vote.",
        "it": "\n⚠️ Qualcuno potrebbe nascondersi tra i ricercatori… se nessuno indovina, voterete.",
    },
    "announce_stargate": {
        "en": "🕵️ Stargate starts with {n} players!\n🕶 Agent Skip: {skip}\n🏷 Teams in play: {teams}\n🧠 The Whistleblower K hides among the others: nobody knows who!\nYour role is secret: check your private chat. The first team to guess the identity wins together with K. Agent Skip must find out who K is by investigating the questions.\n⏱ Moves per person: {moves}",
        "it": "🕵️ Stargate parte con {n} giocatori!\n🕶 Agente Skip: {skip}\n🏷 Squadre in gioco: {teams}\n🧠 Il Whistleblower K si nasconde tra gli altri: nessuno sa chi sia!\nIl tuo ruolo è segreto: controlla la chat privata. La prima squadra che indovina l'identità vince insieme a K. L'agente Skip deve scoprire chi è K indagando sulle domande.\n⏱ Mosse a testa: {moves}",
    },
    "no_delete_perm": {
        "en": "⚠️ I'm not an admin with the “Delete messages” permission, so I can't remove spoilers.",
        "it": "⚠️ Non sono admin con il permesso «Elimina messaggi»: non potrò rimuovere gli spoiler.",
    },
    "dm_patient_a": {
        "en": (
            "You are Patient K 🧠. Send me the name of a famous person or character (real or fictional, with a "
            "Wikipedia page). You won't be able to change it. You will answer the researchers' questions "
            "publicly, within 5 minutes each."
        ),
        "it": (
            "Sei il Paziente K 🧠. Scrivimi il nome di un personaggio famoso (reale o di fantasia, con una pagina "
            "su Wikipedia). Non potrai cambiarlo. Risponderai pubblicamente alle domande dei ricercatori, "
            "entro 5 minuti ciascuna."
        ),
    },
    "dm_patient_s": {
        "en": "You are the Whistleblower K 🧠, in secret. Send me the name of a famous person or character (real or fictional, with a Wikipedia page): it will be the only identity of the round. You must hide among the researchers: ask questions like them (to your own questions you can answer “No”, “Don't know” or “Rephrase”, never “Yes”) and make at most ONE fake attempt (always wrong; any other is ignored). Costs are the same as everyone's. Answer EVERY question {where}, within 5 minutes. Tip: to avoid being found out, answer “Don't know” to some valid questions too, and ask questions whose answer is “No”: yours never get a “Yes”. You win together with the team that guesses the identity. Teams in play: {teams}. Agent Skip ({skip}) investigates the questions: if he picks one of yours, you lose.",
        "it": "Sei il Whistleblower K 🧠, in segreto. Scrivimi il nome di un personaggio famoso (reale o di fantasia, con una pagina su Wikipedia): sarà l'unica identità del round. Devi nasconderti tra i ricercatori: fai domande come loro (alle tue puoi rispondere «No», «Non lo so» o «Riformula», mai «Sì») e fai al massimo UN tentativo fasullo (sempre sbagliato; gli altri vengono ignorati). I costi sono uguali a quelli di tutti. Rispondi a OGNI domanda {where}, entro 5 minuti. Consiglio: per non farti scoprire, rispondi «Non lo so» anche ad alcune domande valide, e fai domande la cui risposta è «No»: le tue non ricevono mai un «Sì». Vinci insieme alla squadra che indovina l'identità. Squadre in gioco: {teams}. L'agente Skip ({skip}) indaga sulle domande: se sceglie una delle tue, perdi.",
    },
    "dm_researcher_a": {
        "en": (
            "You are a researcher 🔬. Patient K is {k}. Ask yes/no questions with /ask <text> and name the "
            "identity with /try <name>, in the group. You have {moves} moves. The first to find the identity "
            "wins together with K."
        ),
        "it": (
            "Sei un ricercatore 🔬. Il Paziente K è {k}. Fai domande sì/no con /ask <testo> e indica l'identità "
            "con /try <nome>, nel gruppo. Hai {moves} mosse. Il primo che scopre l'identità vince insieme a K."
        ),
    },
    "dm_researcher_s": {
        "en": "You are a researcher 🔬 of team {team}. Teams in play: {teams}. Teammates are secret, even to you. Somewhere among the players hides the Whistleblower K, who knows the identity. Use /ask and /try in the group: you have {moves} moves, and “Don't know” and “Rephrase” answers give the move back. The first team to guess the identity wins together with K.",
        "it": "Sei un ricercatore 🔬 della squadra {team}. Squadre in gioco: {teams}. I compagni sono segreti, anche per te. Tra i giocatori si nasconde il Whistleblower K, che conosce l'identità. Usa /ask e /try nel gruppo: hai {moves} mosse, e le risposte «Non lo so» e «Riformula» ti restituiscono la mossa. La prima squadra che indovina l'identità vince insieme a K.",
    },
    "dm_dr_a": {
        "en": "You are Dr. A 🧑‍🔬, the mad scientist behind Project Artichoke. Nobody must find out you are involved: pretend to investigate, ask questions and make attempts to mislead the others (your attempts can never win). You have {moves} moves.\n\nAs soon as K chooses the identity you'll receive it here, and you'll write the names you predict the researchers will try WRONGLY (up to {allowed}). You win alone if nobody guesses the identity and the researchers try at least {needed} of your names. With fewer than {needed} names you can't win: you lose the role and K picks another identity.",
        "it": "Sei il Dr. A 🧑‍🔬, lo scienziato pazzo dietro il Progetto Artichoke. Nessuno deve scoprire che sei coinvolto: fingi di indagare, fai domande e tentativi per sviare gli altri (i tuoi tentativi non possono mai vincere). Hai {moves} mosse.\n\nAppena K sceglie l'identità la riceverai qui, e scriverai i nomi che prevedi i ricercatori tenteranno SBAGLIANDO (fino a {allowed}). Vinci da solo se nessuno indovina l'identità e i ricercatori tentano almeno {needed} dei tuoi nomi. Con meno di {needed} nomi non puoi vincere: perdi il ruolo e K sceglie un'altra identità.",
    },
    "dm_predict": {
        "en": "🤫 K's identity is: {title}\n\n🔮 Now write the names you predict the researchers will try wrongly: one per message, up to {allowed} (famous people or characters with a Wikipedia page, different from the identity). The researchers must try at least {needed} of them (each name counts once) for you to win, so you need to write at least {needed}. /undo removes the last one. You have {secs} seconds: when they are over the round starts, for everybody.",
        "it": "🤫 L'identità di K è: {title}\n\n🔮 Ora scrivi i nomi che prevedi i ricercatori tenteranno sbagliando: uno per messaggio, fino a {allowed} (personaggi famosi con una pagina su Wikipedia, diversi dall'identità). I ricercatori devono tentarne almeno {needed} (ogni nome conta una volta) perché tu vinca, quindi ne devi scrivere almeno {needed}. /undo toglie l'ultimo. Hai {secs} secondi: allo scadere il round parte, per tutti.",
    },
    "predict_wait": {
        "en": "⏳ The identity is set. You can start asking questions in {secs} seconds.",
        "it": "⏳ L'identità è stata scelta. Potrete iniziare a fare domande tra {secs} secondi.",
    },
    "predict_left": {
        "en": "⏳ {secs} seconds left before the questions open.",
        "it": "⏳ Mancano {secs} secondi all'inizio delle domande.",
    },
    "predict_saved": {
        "en": "✅ Saved: {title} ({n}/{allowed}). To be able to win you need at least {needed} names.",
        "it": "✅ Salvato: {title} ({n}/{allowed}). Per poter vincere servono almeno {needed} nomi.",
    },
    "predict_full": {
        "en": "You have already written all the names allowed.",
        "it": "Hai già scritto tutti i nomi consentiti.",
    },
    "predict_dup": {
        "en": "You already wrote that name.",
        "it": "Hai già scritto questo nome.",
    },
    "predict_is_identity": {
        "en": "That is the real identity: it can't be one of your predictions.",
        "it": "Questa è l'identità vera: non può essere una tua previsione.",
    },
    "predict_none": {
        "en": "You have no names to remove.",
        "it": "Non hai nomi da togliere.",
    },
    "predict_undone": {
        "en": "↩️ Removed: {title} ({n}/{allowed}).",
        "it": "↩️ Tolto: {title} ({n}/{allowed}).",
    },
    "dra_dropped": {
        "en": "🔮 The mad scientist (Dr. A) didn't complete his plan in time: the role is cancelled for this round, and there will be no Dr. A vote. K must choose a new identity.",
        "it": "🔮 Lo scienziato pazzo (Dr. A) non ha completato il suo piano in tempo: il ruolo è annullato per questo round e non ci sarà nessun voto su Dr. A. K deve scegliere una nuova identità.",
    },
    "dm_choose_again": {
        "en": "Dr. A didn't prepare his plan in time, so the role is cancelled. Send me a NEW identity (the previous one can't be used again).",
        "it": "Il Dr. A non ha preparato il piano in tempo, quindi il ruolo è annullato. Scrivimi una NUOVA identità (la precedente non si può riusare).",
    },
    "dm_dra_dropped": {
        "en": "⌛ You didn't write enough names in time: you lose the Dr. A role and now play as a researcher. K will choose a new identity, which you don't know.",
        "it": "⌛ Non hai scritto abbastanza nomi in tempo: perdi il ruolo di Dr. A e ora giochi come ricercatore. K sceglierà una nuova identità, che non conosci.",
    },
    "dm_skip": {
        "en": "You are Agent Skip 🕶, a CIA subject in a remote-viewing study, known to all. Your goal: find out who the Whistleblower K is, hiding among the players. Under every question there is a 🔎 button that only you can press: if the question was asked by K you win ALONE; otherwise only you learn that its author is not K (nobody else is told). You earn one investigation every G questions, where G is the number of players (your own questions don't count), and another one at once whenever a player guesses wrong. Unused ones accumulate, but you can investigate at most 3 times per round. When the round ends you have 60 seconds to use those you have accumulated. If you've used all 3, you win alone when nobody guesses the identity. You can ask questions too ({moves} moves). In this private chat you can also try the identity with /try <name> (it costs no move; max 3 attempts, 30 seconds apart): if you guess it, all the answers given so far are reversed (yes ↔ no) in /summary and in the messages in the group.",
        "it": "Sei l'agente Skip 🕶, soggetto CIA di uno studio sul remote viewing, noto a tutti. Il tuo obiettivo: scoprire chi è il Whistleblower K, nascosto tra i giocatori. Sotto ogni domanda c'è un bottone 🔎 che solo tu puoi premere: se la domanda è di K vinci DA SOLO; altrimenti solo tu scopri che chi l'ha fatta non è K (nessun altro viene avvisato). Guadagni un'indagine ogni G domande, dove G è il numero dei giocatori (le tue domande non contano), e un'altra subito ogni volta che un giocatore sbaglia un tentativo. Quelle non usate si accumulano, ma puoi indagare al massimo 3 volte per round. Quando il round finisce hai 60 secondi per usare quelle accumulate. Se le hai usate tutte e 3, vinci da solo quando nessuno indovina l'identità. Puoi fare domande anche tu ({moves} mosse). In questa chat privata puoi anche provare l'identità con /try <nome> (non costa mosse; massimo 3 tentativi, a 30 secondi l'uno dall'altro): se la indovini, tutte le risposte date finora vengono invertite (sì ↔ no) in /summary e nei messaggi del gruppo.",
    },
    "identity_not_found": {
        "en": "I can't find a Wikipedia page with that name. Write it as it appears on Wikipedia (e.g. “Leonardo da Vinci”) and try again.",
        "it": "Non trovo una pagina Wikipedia con questo nome. Scrivilo come compare su Wikipedia (es. «Leonardo da Vinci») e riprova.",
    },
    "identity_not_character": {
        "en": "“{title}” has a Wikipedia page but is not a character (real person, fictional character, deity…). Pick another one.",
        "it": "«{title}» ha una pagina Wikipedia ma non è un personaggio (persona reale, personaggio di fantasia, divinità…). Scegline un altro.",
    },
    "identity_taken": {
        "en": "That identity was already used in this round. Pick a different one.",
        "it": "Questa identità è già stata usata in questo round. Scegline un'altra.",
    },
    "identity_saved": {
        "en": "Got it: {title}. The game can begin!",
        "it": "Ricevuto: {title}. Il gioco può iniziare!",
    },
    "identity_unverified": {
        "en": "⚠️ I couldn't verify this identity on Wikipedia/Wikidata, so I accepted it as is.",
        "it": "⚠️ Non sono riuscito a verificare questa identità su Wikipedia/Wikidata, quindi l'ho accettata così com'è.",
    },
    "choice_timeout": {
        "en": "⌛ Identity not chosen in time: round cancelled.",
        "it": "⌛ Identità non scelta in tempo: round annullato.",
    },
    "play_start_artichoke": {
        "en": (
            "🔬 The investigation begins! Each researcher has {moves} moves (questions and attempts).\n"
            "/ask <text> · /try <name> · /summary · /hold\n"
            "The round ends after 10 minutes without activity."
        ),
        "it": (
            "🔬 Le indagini hanno inizio! Ogni ricercatore ha {moves} mosse (domande e tentativi).\n"
            "/ask <testo> · /try <nome> · /summary · /hold\n"
            "Il round termina dopo 10 minuti di inattività."
        ),
    },
    "play_start_stargate": {
        "en": "🕵️ The hunt begins! Each player has {moves} moves. The first team to name the identity wins together with the Whistleblower K, who is hiding among you. Agent Skip investigates the questions with the 🔎 button.\n/ask <text> · /try <name> · /summary · /hold\nThe round ends after 10 minutes without activity.",
        "it": "🕵️ La caccia inizia! Ogni giocatore ha {moves} mosse. La prima squadra che nomina l'identità vince insieme al Whistleblower K, nascosto tra voi. L'agente Skip indaga sulle domande con il bottone 🔎.\n/ask <testo> · /try <nome> · /summary · /hold\nIl round termina dopo 10 minuti di inattività.",
    },

    # ------------------------------------------------------------ playing
    "round_not_playing": {
        "en": "The round is not in its playing phase right now.",
        "it": "Il round non è in fase di gioco in questo momento.",
    },
    "round_none": {"en": "There is no round in progress.", "it": "Nessun round in corso."},
    "game_paused": {
        "en": "⏸ The round is paused. /ready to resume.",
        "it": "⏸ Il round è in pausa. /ready per riprendere.",
    },
    "ask_forbidden": {"en": "Only researchers can do that.", "it": "Solo i ricercatori possono farlo."},
    "ask_usage": {"en": "Usage: /ask <your question>", "it": "Uso: /ask <la tua domanda>"},
    "asknext_usage": {
        "en": "Usage: /asknext <your question>: it is asked as soon as the current one is answered. /asknext alone removes your queued question.",
        "it": "Uso: /asknext <la tua domanda>: viene posta appena si risponde a quella in corso. /asknext da solo toglie la tua domanda in coda.",
    },
    "queue_added": {
        "en": "⏭ {name}, your question is queued (position {pos}). It costs a move only when it is asked.",
        "it": "⏭ {name}, la tua domanda è in coda (posizione {pos}). Costa una mossa solo quando viene posta.",
    },
    "queue_removed": {
        "en": "↩️ {name}, your queued question is removed.",
        "it": "↩️ {name}, la tua domanda in coda è stata tolta.",
    },
    "queue_already": {
        "en": "You already have a question in the queue: /asknext alone removes it.",
        "it": "Hai già una domanda in coda: /asknext da solo la toglie.",
    },
    "queue_skipped": {
        "en": "⏭ {who}'s queued question was skipped: no moves left.",
        "it": "⏭ La domanda in coda di {who} è stata saltata: mosse esaurite.",
    },
    "summary_queue": {"en": "⏭ Queued: {items}", "it": "⏭ In coda: {items}"},
    "try_usage": {"en": "Usage: /try <character name>", "it": "Uso: /try <nome del personaggio>"},
    "ask_pending": {
        "en": "Wait for {patient} to answer the pending question.",
        "it": "Aspetta che {patient} risponda alla domanda in sospeso.",
    },
    "ask_pending_s": {
        "en": "Wait for the answer to the pending question.",
        "it": "Aspetta la risposta alla domanda in sospeso.",
    },
    "no_moves": {"en": "You have no moves left.", "it": "Non hai più mosse."},
    "question_msg": {
        "en": "❓ {who} ({used}/{limit}): {text}\n\n{patient}, please answer:",
        "it": "❓ {who} ({used}/{limit}): {text}\n\n{patient}, rispondi:",
    },
    "question_msg_s": {
        "en": "❓ {who} ({used}/{limit}): {text}\n\n⏳ Waiting for the Whistleblower's answer…",
        "it": "❓ {who} ({used}/{limit}): {text}\n\n⏳ In attesa della risposta del Whistleblower…",
    },
    "dm_question": {
        "en": "❓ {who} asks: {text}\n\nAnswer within 5 minutes:",
        "it": "❓ {who} chiede: {text}\n\nRispondi entro 5 minuti:",
    },
    "dm_question_own": {
        "en": "❓ You asked: {text}\n\nTo hide among the others you must answer your own question, but never “Yes”:",
        "it": "❓ Hai chiesto: {text}\n\nPer mimetizzarti devi rispondere alla tua domanda, ma mai «Sì»:",
    },
    "dm_question_done": {
        "en": "✅ Answered: {answer}",
        "it": "✅ Risposta data: {answer}",
    },
    "btn_yes": {"en": "✅ Yes", "it": "✅ Sì"},
    "btn_no": {"en": "❌ No", "it": "❌ No"},
    "btn_investigate": {
        "en": "🔎 Investigate",
        "it": "🔎 Indaga",
    },
    "answer_not_patient_s": {
        "en": "Only the Whistleblower can answer.",
        "it": "Solo il Whistleblower può rispondere.",
    },
    "inv_stale": {
        "en": "This investigation is no longer possible.",
        "it": "Questa indagine non è più possibile.",
    },
    "inv_forbidden": {
        "en": "Only Agent Skip can investigate.",
        "it": "Solo l'agente Skip può indagare.",
    },
    "inv_own": {
        "en": "You can't investigate your own question.",
        "it": "Non puoi indagare su una tua domanda.",
    },
    "inv_none": {
        "en": "You have no investigations left.",
        "it": "Non hai più indagini a disposizione.",
    },
    "inv_wait": {
        "en": "No investigation available yet: you earn one every {n} more question(s), or at once when a player guesses wrong.",
        "it": "Nessuna indagine disponibile: ne guadagni una tra {n} domanda/e, o subito quando un giocatore sbaglia un tentativo.",
    },
    "inv_found": {
        "en": "🎯 Found! The player who asked this is the Whistleblower K.",
        "it": "🎯 Trovato! Chi ha fatto questa domanda è il Whistleblower K.",
    },
    "inv_clear": {
        "en": "🔎 {name} is NOT the Whistleblower K. Investigations left: {n}.",
        "it": "🔎 {name} NON è il Whistleblower K. Indagini rimaste: {n}.",
    },
    "inv_available": {
        "en": "🔎 You earned an investigation: you have {n} available ({left} left in total). Press 🔎 under a question to check who asked it.",
        "it": "🔎 Hai guadagnato un'indagine: ne hai {n} a disposizione ({left} in tutto). Premi 🔎 sotto una domanda per verificare chi l'ha fatta.",
    },
    "k_try_ignored": {
        "en": "You already made your fake attempt: the other one was ignored.",
        "it": "Hai già fatto il tuo tentativo fasullo: questo è stato ignorato.",
    },
    "k_where_group": {
        "en": "in the group, with the buttons under the question",
        "it": "nel gruppo, con i bottoni sotto la domanda",
    },
    "k_where_private": {
        "en": "here in private",
        "it": "qui in privato",
    },
    "skip_win_exhausted": {
        "en": "🏁 Round over: nobody named the identity ({ids}), and Agent Skip had used all his investigations. Agent Skip ({skip}) wins alone!",
        "it": "🏁 Round terminato: nessuno ha nominato l'identità ({ids}) e l'agente Skip aveva usato tutte le indagini. L'agente Skip ({skip}) vince da solo!",
    },
    "set_kanswer": {
        "en": "🧠 Stargate: K answers",
        "it": "🧠 Stargate: K risponde",
    },
    "set_kanswer_group": {
        "en": "In the group",
        "it": "Nel gruppo",
    },
    "set_kanswer_private": {
        "en": "In private",
        "it": "In privato",
    },
    "settings_sub_kanswer": {
        "en": "Where the Whistleblower K answers the questions in Stargate. In the group: buttons under every question, the same for all questions so K can't be told apart. In private: K gets the buttons in a private chat with the bot.",
        "it": "Dove risponde il Whistleblower K alle domande in Stargate. Nel gruppo: bottoni sotto ogni domanda, uguali per tutte, così K non si distingue. In privato: K riceve i bottoni in una chat privata con il bot.",
    },
    "btn_unknown": {"en": "🤷 Don't know", "it": "🤷 Non lo so"},
    "btn_rephrase": {"en": "🔄 Rephrase", "it": "🔄 Riformula"},
    "answer_own_only": {
        "en": "To your own question you can only answer “No”, “Don't know” or “Rephrase”.",
        "it": "Alla tua domanda puoi rispondere solo «No», «Non lo so» o «Riformula».",
    },
    "answered_msg": {"en": "❓ {who}: {text}\n\n➡️ {answer}", "it": "❓ {who}: {text}\n\n➡️ {answer}"},
    "res_y": {"en": "YES", "it": "SÌ"},
    "res_n": {"en": "NO", "it": "NO"},
    "res_u": {"en": "DON'T KNOW", "it": "NON LO SO"},
    "res_r": {"en": "PLEASE REPHRASE", "it": "RIFORMULA LA DOMANDA"},
    "res_wrong": {"en": "❌", "it": "❌"},
    "question_closed": {
        "en": "❓ {who}: {text}\n\n⏹ Round over.",
        "it": "❓ {who}: {text}\n\n⏹ Round terminato.",
    },
    "answer_stale": {"en": "This question is no longer pending.", "it": "Questa domanda non è più in attesa."},
    "answer_not_patient": {"en": "Only {patient} can answer this.", "it": "Solo {patient} può rispondere."},
    "answer_timeout": {
        "en": "⌛ {patient} didn't answer in time: round cancelled.\nIdentities: {ids}",
        "it": "⌛ {patient} non ha risposto in tempo: round annullato.\nIdentità: {ids}",
    },
    "answer_timeout_s": {
        "en": "⌛ The Whistleblower didn't answer in time: round cancelled.\nIdentity: {ids}",
        "it": "⌛ Il Whistleblower non ha risposto in tempo: round annullato.\nIdentità: {ids}",
    },
    "try_wrong": {
        "en": "❌ {who}: “{text}” is not the right identity. Moves left for {who}: {left}.",
        "it": "❌ {who}: «{text}» non è l'identità giusta. Mosse rimaste a {who}: {left}.",
    },
    "final_window": {
        "en": "🏁 The round is over, but Agent Skip has {secs} seconds to use the investigations he has accumulated: press 🔎 under the questions. Who is the Whistleblower?",
        "it": "🏁 Il round è finito, ma l'agente Skip ha {secs} secondi per usare le indagini accumulate: premi 🔎 sotto le domande. Chi è il Whistleblower?",
    },
    "secret_try_private": {
        "en": "Try the identity here in private, not in the group (it costs no move; max 3 attempts, 30 seconds apart).",
        "it": "Prova l'identità qui in privato, non nel gruppo (non costa mosse; massimo 3 tentativi, a 30 secondi l'uno dall'altro).",
    },
    "secret_identity_ok": {
        "en": "✅ Correct! All the answers given so far are now reversed (yes ↔ no) in /summary and in the group messages.",
        "it": "✅ Esatto! Tutte le risposte date finora sono ora invertite (sì ↔ no) in /summary e nei messaggi del gruppo.",
    },
    "secret_identity_wrong": {
        "en": "❌ Wrong identity. Attempts left: {left}.",
        "it": "❌ Identità sbagliata. Tentativi rimasti: {left}.",
    },
    "secret_try_none": {
        "en": "You have used all your attempts.",
        "it": "Hai finito i tentativi.",
    },
    "secret_try_wait": {
        "en": "⏳ Wait {secs} more seconds before trying again.",
        "it": "⏳ Aspetta ancora {secs} secondi prima di riprovare.",
    },
    "secret_identity_already": {
        "en": "You already guessed the identity.",
        "it": "Hai già indovinato l'identità.",
    },
    "try_forbidden": {
        "en": "Only researchers can make attempts here.",
        "it": "Qui solo i ricercatori possono fare tentativi.",
    },
    "summary_head_artichoke": {"en": "📋 Summary · Artichoke", "it": "📋 Riepilogo · Artichoke"},
    "summary_head_stargate": {"en": "📋 Summary · Stargate", "it": "📋 Riepilogo · Stargate"},
    "summary_empty": {"en": "No answers yet.", "it": "Ancora nessuna risposta."},
    "summary_pending_s": {
        "en": "⏳ Waiting for the answer: {who}: {text}",
        "it": "⏳ In attesa della risposta: {who}: {text}",
    },
    "summary_pending": {
        "en": "⏳ Waiting for {patient}: {who}: {text}",
        "it": "⏳ In attesa di {patient}: {who}: {text}",
    },
    "summary_moves": {"en": "Moves left: {moves}", "it": "Mosse rimaste: {moves}"},
    "spoiler_removed": {
        "en": "🚫 {name}'s message was removed: spoiler.",
        "it": "🚫 Messaggio di {name} rimosso: era uno spoiler.",
    },

    # ------------------------------------------------------------ /hold
    "hold_usage": {
        "en": "Usage: /hold <minutes> (max 10, decimals allowed)",
        "it": "Uso: /hold <minuti> (max 10, anche decimali)",
    },
    "hold_max": {"en": "The maximum is 10 minutes per pause.", "it": "Il massimo è 10 minuti per pausa."},
    "hold_off": {"en": "Pauses are disabled in this group.", "it": "Le pause sono disattivate in questo gruppo."},
    "hold_admins": {
        "en": "In this group only admins can pause the round.",
        "it": "In questo gruppo solo gli admin possono mettere in pausa il round.",
    },
    "hold_used": {
        "en": "You already used your pause in this round.",
        "it": "Hai già usato la tua pausa in questo round.",
    },
    "hold_already": {"en": "The round is already paused.", "it": "Il round è già in pausa."},
    "hold_none_left": {
        "en": "No pause time left in this round (30 minutes in total).",
        "it": "Nessun tempo di pausa rimasto in questo round (30 minuti in totale).",
    },
    "hold_started": {
        "en": "⏸ {name} paused the round for {dur}. Any player can resume earlier with /ready.",
        "it": "⏸ {name} ha messo in pausa il round per {dur}. Qualsiasi giocatore può riprendere prima con /ready.",
    },
    "hold_ended": {"en": "▶️ The round resumes.", "it": "▶️ Il round riprende."},

    # ------------------------------------------------------------ endings
    "reveal_dr_a": {"en": "\n🧑‍🔬 Dr. A was {name}.", "it": "\n🧑‍🔬 Il Dr. A era {name}."},
    "reveal_predictions": {
        "en": "\n🔮 Dr. A's predictions: {names} → tried {hits}/{total} (needed {needed}).",
        "it": "\n🔮 Previsioni del Dr. A: {names} → tentati {hits}/{total} (ne servivano {needed}).",
    },
    "reveal_patient": {
        "en": "\n🧠 Whistleblower K was {name}.",
        "it": "\n🧠 Il Whistleblower K era {name}.",
    },
    "reveal_skip": {"en": "\n🕶 Agent Skip was {name}.", "it": "\n🕶 L'agente Skip era {name}."},
    "reveal_team": {"en": "\n🏷 {team}: {members}", "it": "\n🏷 {team}: {members}"},
    "solved_artichoke": {
        "en": "🎉 {guesser} found the identity: {title}!\n🏆 Winners: {k} (Patient K) and {guesser}.",
        "it": "🎉 {guesser} ha scoperto l'identità: {title}!\n🏆 Vincitori: {k} (Paziente K) e {guesser}.",
    },
    "team_win": {
        "en": "🏆 Team {team} named the identity: {title}!\nWinners: {winners}",
        "it": "🏆 La squadra {team} ha nominato l'identità: {title}!\nVincitori: {winners}",
    },
    "skip_win": {
        "en": "🕶 Agent Skip ({skip}) found the Whistleblower K: {k}! The Agent wins alone.\nIdentity: {ids}",
        "it": "🕶 L'agente Skip ({skip}) ha scoperto il Whistleblower K: {k}! L'agente vince da solo.\nIdentità: {ids}",
    },
    "no_winner_artichoke": {
        "en": "🏁 Nobody found the identity: {title}. No winner.",
        "it": "🏁 Nessuno ha scoperto l'identità: {title}. Nessun vincitore.",
    },
    "dra_win": {
        "en": "😈 Nobody found the identity ({title}), and the researchers tried {hits} of the {total} names predicted by Dr. A. Dr. A was {a} and wins alone!",
        "it": "😈 Nessuno ha scoperto l'identità ({title}) e i ricercatori hanno tentato {hits} dei {total} nomi previsti dal Dr. A. Il Dr. A era {a} e vince da solo!",
    },
    "no_winner_stargate": {
        "en": "🏁 Round over: nobody named the identity ({ids}). No winner.",
        "it": "🏁 Round terminato: nessuno ha nominato l'identità ({ids}). Nessun vincitore.",
    },
    "none_label": {"en": "none", "it": "nessuno"},
    "vote_option_none": {"en": "No Dr. A", "it": "Nessun Dr. A"},
    "vote_start": {
        "en": "🗳 Nobody found the identity. Is there a Dr. A among you? Vote for who you suspect, or for “No Dr. A” (secret ballot, no changes, not for yourself). The correct option needs strictly more votes than any other. You have {secs} seconds.",
        "it": "🗳 Nessuno ha scoperto l'identità. C'è un Dr. A tra voi? Votate chi sospettate, oppure «Nessun Dr. A» (voto segreto, non modificabile, non per se stessi). L'opzione corretta deve avere strettamente più voti di ogni altra. Avete {secs} secondi.",
    },
    "vote_status": {
        "en": "Votes: {n}/{total}\nLeading: {leaders} ({top})",
        "it": "Voti: {n}/{total}\nIn testa: {leaders} ({top})",
    },
    "vote_status_none": {"en": "Votes: 0/{total}", "it": "Voti: 0/{total}"},
    "vote_closed": {"en": "The vote is closed.", "it": "La votazione è chiusa."},
    "vote_not_player": {
        "en": "Only players of this round can vote.",
        "it": "Possono votare solo i giocatori di questo round.",
    },
    "vote_self": {"en": "You can't vote for yourself.", "it": "Non puoi votare te stesso."},
    "vote_already": {
        "en": "You have already voted: votes can't be changed.",
        "it": "Hai già votato: il voto non si può modificare.",
    },
    "vote_recorded": {"en": "Vote recorded.", "it": "Voto registrato."},
    "vote_ok_dra": {
        "en": "🔎 Dr. A was {a} and has been unmasked! Winners (correct voters): {winners}.\nIdentity: {title}\nVotes: {tally}",
        "it": "🔎 Il Dr. A era {a} ed è stato smascherato! Vincitori (chi ha votato giusto): {winners}.\nIdentità: {title}\nVoti: {tally}",
    },
    "vote_ok_none": {
        "en": "✅ There was no Dr. A, and you got it right! Winners: {winners}.\nIdentity: {title}\nVotes: {tally}",
        "it": "✅ Non c'era nessun Dr. A, e avete indovinato! Vincitori: {winners}.\nIdentità: {title}\nVoti: {tally}",
    },
    "vote_fail_dra": {
        "en": "😈 Dr. A was {a} and escaped the vote. Nobody wins.\nIdentity: {title}\nVotes: {tally}",
        "it": "😈 Il Dr. A era {a} e l'ha fatta franca nel voto. Non vince nessuno.\nIdentità: {title}\nVoti: {tally}",
    },
    "vote_fail_none": {
        "en": "❌ There was no Dr. A, and the vote went wrong. Nobody wins.\nIdentity: {title}\nVotes: {tally}",
        "it": "❌ Non c'era nessun Dr. A, e il voto è sbagliato. Non vince nessuno.\nIdentità: {title}\nVoti: {tally}",
    },

    # ------------------------------------------------------------ statistics
    "role_patient": {"en": "Patient / Whistleblower", "it": "Paziente / Whistleblower"},
    "role_researcher": {"en": "Researcher", "it": "Ricercatore"},
    "role_dr_a": {"en": "Dr. A", "it": "Dr. A"},
    "role_skip": {"en": "Agent Skip", "it": "Agente Skip"},
    "stats_title": {"en": "📊 Group stats", "it": "📊 Statistiche del gruppo"},
    "stats_empty": {
        "en": "No completed rounds in this group yet.",
        "it": "Nessun round completato in questo gruppo.",
    },
    "stats_rounds": {"en": "Rounds played: {total} ({breakdown})", "it": "Round giocati: {total} ({breakdown})"},
    "stats_top_wins": {"en": "🏆 Most round wins", "it": "🏆 Più round vinti"},
    "stats_top_guess": {"en": "🔎 Most identities guessed", "it": "🔎 Più identità indovinate"},
    "stats_mode_best": {"en": "👑 Top winner per mode", "it": "👑 Più vittorie per modalità"},
    "stats_dra": {
        "en": "🧑‍🔬 Least caught Dr. A (min. {min} games): {name}, caught {c}/{n}",
        "it": "🧑‍🔬 Dr. A scoperto meno volte (min. {min} partite): {name}, scoperto {c}/{n}",
    },
    "stats_dra_none": {
        "en": "🧑‍🔬 Least caught Dr. A: not enough data yet (min. {min} games)",
        "it": "🧑‍🔬 Dr. A scoperto meno volte: dati insufficienti (min. {min} partite)",
    },
    "stats_dra_pred": {
        "en": "🔮 Dr. A who predicted the most attempts: {name}, {h} names tried out of {t} written ({n} rounds)",
        "it": "🔮 Dr. A che ha previsto più tentativi: {name}, {h} nomi tentati su {t} scritti ({n} round)",
    },
    "stats_dra_pred_none": {
        "en": "🔮 Dr. A who predicted the most attempts: no data yet",
        "it": "🔮 Dr. A che ha previsto più tentativi: ancora nessun dato",
    },
    "stats_fastest": {
        "en": "⚡ Fastest solve: {name}, {moves} moves",
        "it": "⚡ Soluzione più rapida: {name}, {moves} mosse",
    },
    "stats_skip": {"en": "🕶 Agent Skip wins: {n}", "it": "🕶 Vittorie dell'agente Skip: {n}"},
    "my_title": {"en": "👤 Stats for {name} ({scope})", "it": "👤 Statistiche di {name} ({scope})"},
    "scope_group": {"en": "this group", "it": "questo gruppo"},
    "scope_all": {"en": "all groups", "it": "tutti i gruppi"},
    "my_empty": {"en": "No completed rounds yet.", "it": "Ancora nessun round completato."},
    "my_total": {
        "en": "Rounds: {played} · wins: {wins} ({pct}%)",
        "it": "Round: {played} · vittorie: {wins} ({pct}%)",
    },
    "my_modes": {"en": "By mode (wins/played): {text}", "it": "Per modalità (vittorie/giocati): {text}"},
    "my_roles": {"en": "By role (wins/played): {text}", "it": "Per ruolo (vittorie/giocati): {text}"},
    "my_favorite": {"en": "Most played role: {role} ({n})", "it": "Ruolo più giocato: {role} ({n})"},
    "my_guessed": {"en": "Identities guessed: {n}", "it": "Identità indovinate: {n}"},
    "my_fastest": {"en": "Fastest solve: {moves} moves", "it": "Soluzione più rapida: {moves} mosse"},
    "my_caught": {"en": "Caught as Dr. A: {c} of {n}", "it": "Scoperto come Dr. A: {c} su {n}"},
    "my_pred": {
        "en": "Names predicted as Dr. A: {h} tried out of {t}",
        "it": "Nomi previsti come Dr. A: {h} tentati su {t}",
    },

    # ------------------------------------------------------------ /rules
    "rules_sent": {
        "en": "📩 {name}, I sent you the rules in private.",
        "it": "📩 {name}, ti ho inviato le regole in privato.",
    },
    "rules_general": {
        "en": "📖 Artichoke: how it works\n\nGuess a famous identity (a real or fictional person, a deity…) by asking yes/no questions. Each mode is inspired by a secret psychological program of the Cold War.\n\nMODES\n• Artichoke (2+ players)\n• Stargate (4+ players)\nRead the rules of the mode you play with /rules in a round.\n\nHOW A ROUND STARTS\n1. /newgame: the creator picks the mode and the options.\n2. /join: everyone who wants to play (they must have pressed /start in my private chat). Sign-ups last 5 minutes; /wait <minutes> extends them (max 10 per use, decimals allowed).\n3. The round starts when the sign-ups end, or earlier with /ready (any player who joined, if there are enough players).\n\nMOVES\nEvery player has the same number of moves (questions + attempts together), set by the number of players: 2 → 25 · 3 → 15 · 4-6 → 10 · 7-8 → 7 · 9-15 → 5 · 16+ → 3. Group admins can let the creator choose.\n\nEXTRAS\n• Queue: /asknext <question> queues a question, asked automatically as soon as the current one is answered. One per player; /asknext alone removes yours. It costs a move only when it is asked; if you have none left by then, it is skipped.\n• Joining late: during a round (before the final vote), /join lets a new player in as a researcher. Moves: the average of those left to the current players (rounded, at least 1). In Stargate they join the smallest team.\n• Notification: /nextgame asks me to message you in private when the next round opens in the group (valid for 24 hours). You still have to /join. Send it again to cancel.\n• Pause: /hold <minutes> freezes the round (max 10 minutes, once per player per round, 30 minutes in total); /ready resumes it. Group admins can disable it or restrict it to admins in /settings.\n\nCOMMANDS (in the group)\n• /newgame: create a round.\n• /join: join it, also while it is in progress.\n• /ready: start the round now (while sign-ups are open) or resume it after a pause.\n• /wait <minutes>: extend the sign-ups.\n• /ask <text>: ask a yes/no question.\n• /asknext <text>: queue a question for after the current one.\n• /try <name>: try to name the identity; a wrong attempt costs a move.\n• /summary: questions and answers so far, the question waiting and the moves left\n• /hold <minutes>: pause the round.\n• /nextgame: I message you when the next round opens.\n• /stats: statistics of the group · /mystats: your own.\n• /rules: these rules, in private.\n• /stop: cancel the round (creator or group admins).\n• /settings: group settings, admins only: language, pauses, moves, Dr. A, Dr. A vote, where K answers in Stargate, special modes.",
        "it": "📖 Artichoke: come funziona\n\nIndovina un'identità famosa (una persona reale o di fantasia, una divinità…) facendo domande sì/no. Ogni modalità è ispirata a un programma psicologico segreto della Guerra Fredda.\n\nMODALITÀ\n• Artichoke (2+ giocatori)\n• Stargate (4+ giocatori)\nLe regole della modalità che giochi si leggono con /rules durante un round.\n\nCOME INIZIA UN ROUND\n1. /newgame: chi lo scrive sceglie la modalità e le opzioni.\n2. /join: chiunque voglia giocare (deve aver premuto /start nella mia chat privata). Le iscrizioni durano 5 minuti; /wait <minuti> le prolunga (max 10 per volta, anche decimali).\n3. Il round parte quando finiscono le iscrizioni, o prima con /ready (qualsiasi giocatore iscritto, se ci sono abbastanza giocatori).\n\nMOSSE\nOgni giocatore ha lo stesso numero di mosse (domande e tentativi insieme), deciso dal numero di giocatori: 2 → 25 · 3 → 15 · 4-6 → 10 · 7-8 → 7 · 9-15 → 5 · 16+ → 3. Gli admin del gruppo possono far scegliere a chi crea il round.\n\nEXTRA\n• Coda: /asknext <domanda> mette in coda una domanda, posta in automatico appena si risponde a quella in corso. Una a testa; /asknext da solo toglie la tua. Costa una mossa solo quando viene posta; se a quel punto non ne hai più, viene saltata.\n• Unirsi in ritardo: durante un round (prima del voto finale), /join fa entrare un nuovo giocatore come ricercatore. Mosse: la media di quelle rimaste ai giocatori attuali (arrotondata, almeno 1). In Stargate entra nella squadra più piccola.\n• Avviso: /nextgame mi chiede di scriverti in privato quando si apre il prossimo round nel gruppo (valido 24 ore). Dovrai comunque fare /join. Rimandalo per annullare.\n• Pausa: /hold <minuti> ferma il round (max 10 minuti, una volta a testa per round, 30 minuti in totale); /ready lo riprende. Gli admin del gruppo possono disattivarla o limitarla agli admin in /settings.\n\nCOMANDI (nel gruppo)\n• /newgame: crea un round.\n• /join: unisciti al round, anche mentre è in corso.\n• /ready: avvia subito il round (con le iscrizioni aperte) oppure riprendilo dopo una pausa.\n• /wait <minuti>: prolunga le iscrizioni.\n• /ask <testo>: fai una domanda sì/no.\n• /asknext <testo>: metti in coda una domanda per dopo quella in corso.\n• /try <nome>: prova a nominare l'identità; un tentativo sbagliato costa una mossa.\n• /summary: domande e risposte finora, la domanda in attesa e le mosse rimaste\n• /hold <minuti>: metti in pausa il round.\n• /nextgame: ti scrivo quando si apre il prossimo round.\n• /stats: statistiche del gruppo · /mystats: le tue.\n• /rules: queste regole, in privato.\n• /stop: annulla il round (chi l'ha creato o gli admin del gruppo).\n• /settings: impostazioni del gruppo, solo admin: lingua, pause, mosse, Dr. A, voto su Dr. A, dove risponde K in Stargate, modalità speciali.",
    },
    "rules_artichokemode": {
        "en": "🧪 Artichoke: rules\n\nInspired by Project Artichoke, the CIA experiments on interrogation and amnesia. 2+ players.\n\nGOAL\nFind the secret identity of Patient K by asking yes/no questions.\n\nROLES (drawn at random)\n• 🧠 Patient K (1 player): secretly picks a famous identity with a Wikipedia page, then answers every question in the group: Yes, No, Don't know or Rephrase. If K doesn't answer within 5 minutes, the round is cancelled.\n• 🔬 Researchers (everyone else): ask questions and try to name the identity.\n• 🧑‍🔬 Dr. A (only with 5+ players): a secret saboteur who knows the identity. He pretends to be a researcher (his attempts never win) and has his own way to win, see “Dr. A” below. Group admins choose how often he appears in /settings (default: 50% of the rounds).\n\nMOVES\nEveryone who asks (researchers and Dr. A) has the same number of moves (see the general rules).\n• /ask <question>: a yes/no question, one at a time. A “Don't know” answer gives the move back; so does “Rephrase”, K's invitation to ask the question differently, when a clear yes/no isn't possible.\n• /try <name>: an attempt to name the identity. A wrong attempt costs a move.\n\nDR. A\nAs soon as K has chosen the identity, it is sent to Dr. A in private. Dr. A then has to predict the researchers' mistakes by writing to the bot the WRONG identities he expects the opponents to try during the round: one per researcher, at most 7. He has 25 seconds per name allowed.\n• For Dr. A to win, the researchers must therefore try at least half of the names allowed, rounded up. Each name counts once, and only wrong attempts by researchers count.\n• If Dr. A writes fewer names than the minimum required, he can't win: he loses the role and becomes a researcher, everybody is told, K picks a new identity (the old one can't be reused).\n• The wait also happens in rounds without Dr. A (unless the group settings say otherwise): his presence is generally revealed to the researchers only at the end of the round.\n\nHOW THE ROUND ENDS\n• A researcher names the identity and wins together with K; everyone else (Dr. A too) loses.\n• All the researchers run out of moves, or 10 minutes pass without activity: nobody named the identity, see below.\n\nIF NOBODY NAMES THE IDENTITY\n1. If Dr. A is in the round and the researchers tried enough of the names he predicted, Dr. A wins alone.\n2. Otherwise everybody loses, unless group admins enabled the Dr. A vote (see below).\nAt the end the bot always reveals Dr. A and his predictions.\n\nTHE DR. A VOTE (optional, off by default)\nEverybody votes for 90 seconds: secret ballot, no changes, no self-votes; the bot shows the current leader after each vote. The options are the other players and “No Dr. A”. The right option (Dr. A, or “No Dr. A” if he isn't in the game) must get strictly more votes than any other, so ties don't count. Only the players who voted for it win; otherwise nobody wins.\n\nSPECIAL VARIANT\n🩺 Munchausen: whoever started the round is automatically Patient K. All the other roles are drawn at random.",
        "it": "🧪 Artichoke: regole\n\nIspirata al Progetto Artichoke, gli esperimenti della CIA su interrogatori e amnesia. 2+ giocatori.\n\nOBIETTIVO\nScoprire l'identità segreta del Paziente K facendo domande sì/no.\n\nRUOLI (estratti a caso)\n• 🧠 Paziente K (1 giocatore): sceglie in segreto un'identità famosa con una pagina su Wikipedia, poi risponde a ogni domanda nel gruppo: Sì, No, Non lo so o Riformula. Se K non risponde entro 5 minuti, il round viene annullato.\n• 🔬 Ricercatori (tutti gli altri): fanno domande e cercano di nominare l'identità.\n• 🧑‍🔬 Dr. A (solo con 5+ giocatori): un sabotatore segreto che conosce l'identità. Finge di essere un ricercatore (i suoi tentativi non vincono mai) e ha un modo suo di vincere, vedi «Dr. A» più sotto. Gli admin del gruppo scelgono quanto spesso compare in /settings (di default: nel 50% dei round).\n\nMOSSE\nChi fa domande (ricercatori e Dr. A) ha lo stesso numero di mosse (vedi le regole generali).\n• /ask <domanda>: una domanda sì/no, una alla volta. Con la risposta «Non lo so» la mossa ti viene restituita; lo stesso con «Riformula», l'invito di K a porre la domanda in un altro modo quando un sì/no netto non è possibile.\n• /try <nome>: un tentativo di nominare l'identità. Un tentativo sbagliato costa una mossa.\n\nDR. A\nAppena K ha scelto l'identità, questa viene comunicata al Dr. A in privato. A questo punto il Dr. A dovrà cercare di prevedere gli errori dei ricercatori scrivendo al bot le identità ERRATE che presume verranno tentate dagli avversari nel corso del round: uno per ricercatore, al massimo 7. Ha 25 secondi per ogni nome consentito.\n• Affinché il Dr. A vinca, i ricercatori dovranno quindi tentare almeno metà dei nomi consentiti, arrotondata per eccesso. Ogni nome conta una volta, e contano solo i tentativi sbagliati dei ricercatori.\n• Se il Dr. A scrive meno nomi del minimo richiesto, non può vincere: perde il ruolo e diventa un ricercatore, tutti vengono avvisati, K sceglie una nuova identità (la vecchia non si può riusare).\n• L'attesa è presente anche nelle partite in cui non c'è il Dr. A (salvo diverse impostazioni del gruppo): la sua presenza viene generalmente rivelata ai ricercatori solo a fine partita.\n\nCOME FINISCE IL ROUND\n• Un ricercatore nomina l'identità e vince insieme a K; tutti gli altri (anche il Dr. A) perdono.\n• Tutti i ricercatori finiscono le mosse, oppure passano 10 minuti senza attività: nessuno ha nominato l'identità, vedi sotto.\n\nSE NESSUNO NOMINA L'IDENTITÀ\n1. Se il Dr. A è nel round e i ricercatori hanno tentato abbastanza dei nomi che aveva previsto, il Dr. A vince da solo.\n2. Altrimenti perdono tutti, a meno che gli admin del gruppo abbiano attivato il voto su Dr. A (vedi sotto).\nAlla fine il bot rivela sempre il Dr. A e le sue previsioni.\n\nIL VOTO SU DR. A (facoltativo, disattivato di default)\nTutti votano per 90 secondi: voto segreto, non modificabile, non per se stessi; il bot mostra chi è in testa dopo ogni voto. Le opzioni sono gli altri giocatori e «Nessun Dr. A». L'opzione giusta (il Dr. A, oppure «Nessun Dr. A» se non è in gioco) deve avere strettamente più voti di ogni altra, quindi i pareggi non contano. Vincono solo i giocatori che l'hanno votata; altrimenti non vince nessuno.\n\nVARIANTE SPECIALE\n🩺 Munchausen: chi ha avviato il round è automaticamente il Paziente K. Tutti gli altri ruoli sono estratti a caso.",
    },
    "rules_stargatemode": {
        "en": "🕵️ Stargate: rules\n\nInspired by the Stargate Project, the CIA remote-viewing program. 4+ players, with 2 to 4 teams chosen by the creator.\n\nGOAL\nThe teams race to name a secret identity by asking yes/no questions. Hidden among the researchers is the Whistleblower K, who answers the questions. Agent Skip tries to find K by investigating the questions.\n\nSETUP\n• Minimum players:\n   · 2 teams → 4\n   · 3 teams → 8\n   · 4 teams → 10\n• Besides K and Agent Skip, the researchers are split into teams of the SAME size. If the players can't be split evenly, the bot says which numbers of players work and the round doesn't start.\n• Teams get random names among Grill Flame, Center Lane, Sun Streak and Gondola Wish. Everyone knows the teams in play and their own team, but not their teammates.\n\nROLES\n• 🔬 Researchers: find the identity with their team.\n• 🧠 Whistleblower K: SECRET. Hides among the researchers and chooses the secret identity. K answers every question with the buttons under it (or in private, if the group admins chose so in /settings): the buttons are the same under every question and the answer is published without saying who gave it. To blend in, K also asks questions like the researchers, and can answer their own with “No”, “Don't know” or “Rephrase” (never “Yes”). K can make ONE fake attempt, always wrong; any other is ignored. Tip: to avoid being found out, K should answer “Don't know” to some valid questions too and ask questions whose answer is “No”.\n• 🕶 Agent Skip: KNOWN to all. Must find out who K is by investigating the questions.\n\nMOVES\n• Everyone (K and Agent Skip too) has the same number of moves (see the general rules).\n• /ask <question>: a yes/no question, one at a time. /try <name>: an attempt to name the identity.\n• “Don't know” and “Rephrase” (an invitation to ask differently) give the move back, for everyone. /summary shows the moves left.\n\nAGENT SKIP\n• Under every question there is a 🔎 Investigate button that only Skip can press. If the question was asked by K, Skip wins ALONE. If not, only Skip learns that its author is not K: nobody else is told.\n• Skip earns one investigation every G questions, where G is the number of players (Skip's own questions don't count), and another one at once for every wrong attempt (by a researcher or K). Unused investigations accumulate, but Skip can make at most 3 per round. If Skip presses the button with none available, only Skip is told.\n• Skip can also ask questions. In private chat with the bot Skip can try the identity with /try <name> (it costs no move; max 3 attempts, 30 seconds apart): if Skip guesses it, all the answers given so far are reversed (yes ↔ no) in /summary and in the group messages. Skip's attempts can never win the round.\n\nEND OF THE ROUND\nThe round ends when a team names the identity, when all researchers are out of moves, or after 10 minutes without activity. Then, if Skip has accumulated investigations, Skip has 60 seconds to use them.\n\nWHO WINS\n• The first team that names the identity wins together with K.\n• Agent Skip wins ALONE (everyone else loses) by investigating a question of K, even in the last 60 seconds.\n• If Skip has used all 3 investigations and nobody names the identity, Skip wins ALONE.\n• If nobody names the identity and Skip still has investigations, nobody wins.\n\nSPECIAL VARIANT (if group admins enabled it in /settings)\n🌀 Psychosis: whoever started the round is automatically Agent Skip. All the other roles are drawn at random.",
        "it": "🕵️ Stargate: regole\n\nIspirata al Progetto Stargate, il programma CIA di remote viewing. 4+ giocatori, con 2-4 squadre scelte da chi crea il round.\n\nOBIETTIVO\nLe squadre gareggiano per nominare un'identità segreta facendo domande sì/no. Tra i ricercatori si nasconde il Whistleblower K, che risponde alle domande. L'agente Skip cerca di scoprire K indagando sulle domande.\n\nPREPARAZIONE\n• Giocatori minimi:\n   · 2 squadre → 4\n   · 3 squadre → 8\n   · 4 squadre → 10\n• Oltre a K e all'agente Skip, i ricercatori sono divisi in squadre della STESSA dimensione. Se i giocatori non si dividono in modo uguale, il bot dice quali numeri di giocatori vanno bene e il round non parte.\n• Le squadre hanno nomi estratti a caso tra Grill Flame, Center Lane, Sun Streak e Gondola Wish. Tutti conoscono le squadre in gioco e la propria, ma non i compagni.\n\nRUOLI\n• 🔬 Ricercatori: scoprono l'identità con la propria squadra.\n• 🧠 Whistleblower K: SEGRETO. Si nasconde tra i ricercatori e sceglie l'identità segreta. K risponde a ogni domanda con i bottoni sotto di essa (o in privato, se gli admin del gruppo l'hanno scelto in /settings): i bottoni sono uguali sotto ogni domanda e la risposta viene pubblicata senza dire chi l'ha data. Per mimetizzarsi, K fa domande come i ricercatori e può rispondere alle proprie con «No», «Non lo so» o «Riformula» (mai «Sì»). K può fare UN solo tentativo fasullo, sempre sbagliato; gli altri vengono ignorati. Consiglio: per non farsi scoprire, K dovrebbe rispondere «Non lo so» anche ad alcune domande valide e fare domande la cui risposta è «No».\n• 🕶 Agente Skip: NOTO a tutti. Deve scoprire chi è K indagando sulle domande.\n\nMOSSE\n• Tutti (anche K e l'agente Skip) hanno lo stesso numero di mosse (vedi le regole generali).\n• /ask <domanda>: una domanda sì/no, una alla volta. /try <nome>: un tentativo di nominare l'identità.\n• «Non lo so» e «Riformula» (invito a chiedere in modo diverso) restituiscono la mossa, per tutti. /summary mostra le mosse rimaste.\n\nAGENTE SKIP\n• Sotto ogni domanda c'è un bottone 🔎 Indaga che solo Skip può premere. Se la domanda è di K, Skip vince DA SOLO. Altrimenti solo Skip scopre che chi l'ha fatta non è K: nessun altro viene avvisato.\n• Skip guadagna un'indagine ogni G domande, dove G è il numero dei giocatori (le domande di Skip non contano), e un'altra subito per ogni tentativo sbagliato (di un ricercatore o di K). Quelle non usate si accumulano, ma Skip può farne al massimo 3 per round. Se Skip preme il bottone senza averne a disposizione, viene avvisato solo lui.\n• Skip può fare anche domande. Nella chat privata con il bot può provare l'identità con /try <nome> (non costa mosse; massimo 3 tentativi, a 30 secondi l'uno dall'altro): se la indovina, tutte le risposte date finora vengono invertite (sì ↔ no) in /summary e nei messaggi del gruppo. I tentativi di Skip non possono mai far vincere il round.\n\nFINE DEL ROUND\nIl round finisce quando una squadra nomina l'identità, quando tutti i ricercatori hanno finito le mosse, o dopo 10 minuti di inattività. Poi, se Skip ha indagini accumulate, ha 60 secondi per usarle.\n\nCHI VINCE\n• La prima squadra che nomina l'identità vince insieme a K.\n• L'agente Skip vince DA SOLO (tutti gli altri perdono) indagando su una domanda di K, anche negli ultimi 60 secondi.\n• Se Skip ha usato tutte e 3 le indagini e nessuno nomina l'identità, Skip vince DA SOLO.\n• Se nessuno nomina l'identità e Skip ha ancora indagini, non vince nessuno.\n\nVARIANTE SPECIALE (se gli admin del gruppo l'hanno attivata in /settings)\n🌀 Psychosis: chi ha avviato il round è automaticamente l'agente Skip. Tutti gli altri ruoli sono estratti a caso.",
    },
}
