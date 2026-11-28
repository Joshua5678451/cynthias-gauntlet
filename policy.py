_DMG_CACHE = {}

_TYPE_CHART = {
    "normal":   (set(), {"rock", "steel"}, {"ghost"}),
    "fire":     ({"grass", "ice", "bug", "steel"}, {"fire", "water", "rock", "dragon"}, set()),
    "water":    ({"fire", "ground", "rock"}, {"water", "grass", "dragon"}, set()),
    "grass":    ({"water", "ground", "rock"}, {"fire", "grass", "poison", "flying", "bug", "dragon", "steel"}, set()),
    "electric": ({"water", "flying"}, {"electric", "grass", "dragon"}, {"ground"}),
    "ice":      ({"grass", "ground", "flying", "dragon"}, {"fire", "water", "ice", "steel"}, set()),
    "fighting": ({"normal", "ice", "rock", "dark", "steel"}, {"poison", "flying", "psychic", "bug"}, {"ghost"}),
    "poison":   ({"grass"}, {"poison", "ground", "rock", "ghost"}, {"steel"}),
    "ground":   ({"fire", "electric", "poison", "rock", "steel"}, {"grass", "bug"}, {"flying"}),
    "flying":   ({"grass", "fighting", "bug"}, {"electric", "rock", "steel"}, set()),
    "psychic":  ({"fighting", "poison"}, {"psychic", "steel"}, {"dark"}),
    "bug":      ({"grass", "psychic", "dark"}, {"fire", "fighting", "poison", "flying", "ghost", "steel"}, set()),
    "rock":     ({"fire", "ice", "flying", "bug"}, {"fighting", "ground", "steel"}, set()),
    "ghost":    ({"psychic", "ghost"}, {"dark", "steel"}, {"normal"}),
    "dragon":   ({"dragon"}, {"steel"}, set()),
    "dark":     ({"psychic", "ghost"}, {"fighting", "dark", "steel"}, set()),
    "steel":    ({"ice", "rock"}, {"fire", "water", "electric", "steel"}, set()),
}

_PRIORITY = {
    "extreme-speed": 2,
    "bullet-punch": 1,
    "quick-attack": 1,
    "ice-shard": 1,
    "mach-punch": 1,
    "vacuum-wave": 1,
    "shadow-sneak": 1,
    "aqua-jet": 1,
}

_RECOIL = {
    "brave-bird": 0.33,
    "double-edge": 0.33,
    "volt-tackle": 0.33,
    "take-down": 0.25,
}

_HIGH_CRIT = {
    "night-slash",
    "stone-edge",
    "slash",
    "shadow-claw",
    "psycho-cut",
    "cross-poison",
    "leaf-blade",
    "air-cutter",
}

_KNOWN_OPP_STATS = {
    "spiritomb":        {"hp": 125, "atk": 112, "def": 128, "spa": 112, "spd": 128, "spe": 55},
    "roserade":         {"hp": 135, "atk": 90,  "def": 75,  "spa": 145, "spd": 125, "spe": 110},
    "gastrodon":        {"hp": 186, "atk": 103, "def": 88,  "spa": 112, "spd": 102, "spe": 59},
    "lucario":          {"hp": 145, "atk": 130, "def": 90,  "spa": 135, "spd": 90,  "spe": 110},
    "milotic":          {"hp": 170, "atk": 80,  "def": 99,  "spa": 120, "spd": 145, "spe": 101},
    "garchomp":         {"hp": 183, "atk": 150, "def": 115, "spa": 100, "spd": 105, "spe": 122},
    "giratina-altered": {"hp": 225, "atk": 120, "def": 140, "spa": 120, "spd": 140, "spe": 110},
    "togekiss":         {"hp": 160, "atk": 70,  "def": 115, "spa": 140, "spd": 135, "spe": 100},
    "bronzong":         {"hp": 142, "atk": 109, "def": 136, "spa": 99,  "spd": 136, "spe": 53},
    "glaceon":          {"hp": 140, "atk": 80,  "def": 130, "spa": 150, "spd": 115, "spe": 85},
}

_OPP_TYPES = {
    "spiritomb": ("ghost", "dark"),
    "roserade": ("grass", "poison"),
    "gastrodon": ("water", "ground"),
    "lucario": ("fighting", "steel"),
    "milotic": ("water",),
    "garchomp": ("dragon", "ground"),
    "giratina-altered": ("ghost", "dragon"),
    "togekiss": ("normal", "flying"),
    "bronzong": ("steel", "psychic"),
    "glaceon": ("ice",),
}

_KNOWN_OPP_MOVES = {
    "spiritomb":        (("dark-pulse", "dark", "special", 80, 100), ("shadow-ball", "ghost", "special", 80, 100)),
    "roserade":         (("sludge-bomb", "poison", "special", 90, 100), ("energy-ball", "grass", "special", 80, 100)),
    "gastrodon":        (("earthquake", "ground", "physical", 100, 100), ("surf", "water", "special", 95, 100), ("ice-beam", "ice", "special", 95, 100)),
    "lucario":          (("aura-sphere", "fighting", "special", 90, 100), ("close-combat", "fighting", "physical", 120, 100), ("flash-cannon", "steel", "special", 80, 100), ("extreme-speed", "normal", "physical", 80, 100)),
    "milotic":          (("hydro-pump", "water", "special", 120, 80), ("ice-beam", "ice", "special", 95, 100), ("surf", "water", "special", 95, 100), ("dragon-pulse", "dragon", "special", 90, 100)),
    "garchomp":         (("earthquake", "ground", "physical", 100, 100), ("dragon-claw", "dragon", "physical", 80, 100), ("stone-edge", "rock", "physical", 100, 80)),
    "giratina-altered": (("shadow-force", "ghost", "physical", 120, 100), ("dragon-claw", "dragon", "physical", 80, 100), ("aura-sphere", "fighting", "special", 90, 100), ("earth-power", "ground", "special", 90, 100)),
}

_STAGE_MULT = {
    0: 1.0, 1: 1.5, 2: 2.0, 3: 2.5, 4: 3.0, 5: 3.5, 6: 4.0,
    -1: 0.6667, -2: 0.5, -3: 0.4, -4: 0.3333, -5: 0.2857, -6: 0.25,
}

_FILLERS = {"swinub", "ralts", "pichu"}


def _type_eff(move_type, def_types):
    mult = 1.0
    sup, res, imm = _TYPE_CHART.get(move_type, (set(), set(), set()))
    for d in def_types:
        if d in imm:
            return 0.0
        if d in sup:
            mult *= 2.0
        elif d in res:
            mult *= 0.5
    return mult


def _dmg_cached(a_stat, d_stat, power, m_type, own_types, opp_types, roll=0.925, burned=False):
    key = (a_stat, d_stat, power, m_type, own_types, opp_types, roll, burned)
    res = _DMG_CACHE.get(key)
    if res is not None:
        return res
    eff = _type_eff(m_type, opp_types)
    if eff <= 0.0:
        _DMG_CACHE[key] = 0.0
        return 0.0
    stab = 1.5 if m_type in own_types else 1.0
    base = ((22 * power * a_stat) // max(1, d_stat)) // 50
    if burned:
        base >>= 1
    base += 2
    dmg = float(max(1, int(int(int(base * roll) * stab) * eff)))
    _DMG_CACHE[key] = dmg
    return dmg


def _eval_move(ast, astg, dst, dstg, mv, ot, dt, roll=0.925, brn=False):
    pwr = mv.get("power") or 0
    if pwr <= 0:
        return 0.0
    cat = mv.get("category", "physical")
    if cat == "physical":
        a = int(ast.get("atk", 100) * _STAGE_MULT.get(astg.get("attack", 0), 1.0))
        d = int(dst.get("def", 100) * _STAGE_MULT.get(dstg.get("defense", 0), 1.0))
        is_brn = brn
    else:
        a = int(ast.get("spa", 100) * _STAGE_MULT.get(astg.get("sp_atk", 0), 1.0))
        d = int(dst.get("spd", 100) * _STAGE_MULT.get(dstg.get("sp_def", 0), 1.0))
        is_brn = False
    return _dmg_cached(a, d, pwr, mv.get("type", "normal"), ot, dt, roll, is_brn)


def _analyze_history(state):
    """Single-pass scan to detect boss scaling and exact cumulative damage dealt to opponent."""
    hist = state.get("battle_history")
    if not hist:
        return None, {}
    boss = None
    opp_dmg_taken = {}
    party = None
    last_mv = None
    for ev in hist:
        et = ev.get("type")
        if et == "move_used":
            last_mv = ev
        elif et == "damage":
            amt = ev.get("amount", 0)
            if ev.get("side") == "b":
                sp = str(ev.get("pokemon", "")).lower()
                opp_dmg_taken[sp] = opp_dmg_taken.get(sp, 0) + amt
            if boss is None and last_mv and not ev.get("crit") and amt > 1:
                if party is None:
                    party = {}
                    act = state.get("active_pokemon") or {}
                    if act.get("species"):
                        party[str(act["species"]).lower()] = act
                    for b in (state.get("bench") or ()):
                        if b.get("species"):
                            party[str(b["species"]).lower()] = b
                side = last_mv.get("side")
                mid = str(last_mv.get("move", "")).lower()
                if side == "a":
                    amon = party.get(str(last_mv.get("pokemon", "")).lower())
                    def_sp = str(ev.get("pokemon", "")).lower()
                    dst = _KNOWN_OPP_STATS.get(def_sp)
                    if amon and dst:
                        mobj = next((m for m in (amon.get("moves") or ()) if str(m.get("identifier", "")).lower() == mid), None)
                        if mobj and (mobj.get("power") or 0) > 0:
                            mn = _eval_move(amon.get("stats") or {}, {}, dst, {}, mobj, tuple(amon.get("types") or ()), _OPP_TYPES.get(def_sp, ()), 0.85)
                            if amt < mn - 1:
                                boss = True
                            elif amt > int(mn * 0.90) + 1:
                                boss = False
                elif side == "b":
                    asp_b = str(last_mv.get("pokemon", "")).lower()
                    ast_b = _KNOWN_OPP_STATS.get(asp_b)
                    dmon = party.get(str(ev.get("pokemon", "")).lower())
                    if ast_b and dmon:
                        omv = next((x for x in _KNOWN_OPP_MOVES.get(asp_b, ()) if x[0] == mid), None)
                        if omv:
                            mx = _eval_move(ast_b, {}, dmon.get("stats") or {}, {}, {"power": omv[3], "type": omv[1], "category": omv[2]}, _OPP_TYPES.get(asp_b, ()), tuple(dmon.get("types") or ()), 1.00)
                            if amt > mx + 1:
                                boss = True
                            elif amt < int(mx * 1.10) - 1:
                                boss = False
    return boss, opp_dmg_taken


def _opp_best_reply(osp, otypes, ostats, ostg, ostatus, dtypes, dstats, dstg, mult_b):
    mvs = _KNOWN_OPP_MOVES.get(osp)
    if not mvs:
        mvs = tuple((t, t, "special" if t in ("fire", "water", "grass", "electric", "ice", "psychic", "dragon", "dark") else "physical", 95, 100) for t in (otypes or ("normal",)))
    best_ed, best_max = 0.0, 0.0
    brn = (ostatus == "burn")
    for _, mt, mc, pwr, acc in mvs:
        fake = {"power": pwr, "type": mt, "category": mc}
        da = _eval_move(ostats, ostg, dstats, dstg, fake, otypes, dtypes, 0.925, brn) * mult_b
        dm = _eval_move(ostats, ostg, dstats, dstg, fake, otypes, dtypes, 1.00, brn) * mult_b
        ed = da * (acc * 0.01)
        if ed > best_ed:
            best_ed = ed
            best_max = dm
    return best_ed, best_max


def _pick_best_replacement(state, switch_actions, osp, otypes, ostats, ostg, ostatus, ohp, ospe, mult_a, mult_b):
    bmap = {b.get("index"): b for b in (state.get("bench") or ())}
    best_s, best_sc = switch_actions[0], -1e9
    for sa in switch_actions:
        mon = bmap.get(sa.get("index"))
        if not mon or mon.get("fainted") or mon.get("hp_percent", 0.0) <= 0.0:
            continue
        sp = str(mon.get("species", "")).lower()
        st = mon.get("stats") or {}
        stg = mon.get("stat_stages") or {}
        tps = tuple(mon.get("types") or ())
        mhp = float(mon.get("current_hp") or st.get("hp", 100))
        mspe = st.get("spe", 100) * _STAGE_MULT.get(stg.get("speed", 0), 1.0) * (0.25 if mon.get("status") == "paralysis" else 1.0)
        faster = mspe > ospe
        brn = (mon.get("status") == "burn")

        max_ed, can_ko, prio_ko, can_2hko = 0.0, False, False, False
        for mv in (mon.get("moves") or ()):
            if (mv.get("pp") or 0) <= 0:
                continue
            mid = str(mv.get("identifier", "")).lower()
            acc = (mv.get("accuracy") or 100) * 0.01
            crit_mult = 1.125 if mid in _HIGH_CRIT else 1.0625
            da = _eval_move(st, stg, ostats, ostg, mv, tps, otypes, 0.925, brn) * mult_a
            dm = _eval_move(st, stg, ostats, ostg, mv, tps, otypes, 0.85, brn) * mult_a
            ed = da * acc * crit_mult
            if ed > max_ed:
                max_ed = ed
            if dm >= ohp and acc >= 0.85:
                can_ko = True
                if _PRIORITY.get(mid, 0) > 0:
                    prio_ko = True
            if dm * 2 >= ohp and acc >= 0.85:
                can_2hko = True

        inc_ed, inc_max = _opp_best_reply(osp, otypes, ostats, ostg, ostatus, tps, st, {}, mult_b)
        surv = mhp > inc_max
        surv2 = mhp > inc_ed * 2

        sc = (max_ed / ohp) * 1600.0 - (inc_ed / max(mhp, 1.0)) * 750.0
        if sp not in _FILLERS:
            sc += 1200.0
        else:
            sc -= 1500.0

        if can_ko and (faster or prio_ko):
            sc += 9500.0
        elif can_ko and surv:
            sc += 6000.0
        elif can_2hko and faster and surv:
            sc += 3400.0
        elif can_2hko and surv2:
            sc += 2600.0
        elif faster and surv:
            sc += 1700.0
        elif surv:
            sc += 800.0

        if sc > best_sc:
            best_sc = sc
            best_s = sa
    return best_s


def choose_move(state: dict) -> dict:
    try:
        legal = state.get("legal_actions")
        if not legal:
            return {"action": "struggle"}

        boss_flag, opp_dmg_taken = _analyze_history(state)
        mult_a = 0.85 if boss_flag is True else (1.0 if boss_flag is False else 0.90)
        mult_b = 1.15 if boss_flag is True else (1.0 if boss_flag is False else 1.08)

        m_acts = [a for a in legal if a.get("action") == "move"]
        s_acts = [a for a in legal if a.get("action") == "switch"]

        opp = state.get("opponent_active") or {}
        osp = str(opp.get("species", "")).lower()
        otypes = tuple(opp.get("types") or ())
        ostats = _KNOWN_OPP_STATS.get(osp, {"hp": 155, "atk": 115, "def": 105, "spa": 115, "spd": 105, "spe": 100})
        ostg = opp.get("stat_stages") or {}
        ostatus = opp.get("status")

        max_ohp = ostats["hp"]
        pct_ohp = max(1.0, max_ohp * (opp.get("hp_percent", 100.0) * 0.01))
        if osp in opp_dmg_taken and opp.get("hp_percent", 100.0) < 100.0:
            exact_ohp = max(1.0, float(max_ohp - opp_dmg_taken[osp]))
            ohp = exact_ohp if abs(exact_ohp - pct_ohp) <= max_ohp * 0.05 else pct_ohp
        else:
            ohp = pct_ohp

        ospe = ostats["spe"] * _STAGE_MULT.get(ostg.get("speed", 0), 1.0) * (0.25 if ostatus == "paralysis" else 1.0)

        if not m_acts:
            if s_acts:
                return _pick_best_replacement(state, s_acts, osp, otypes, ostats, ostg, ostatus, ohp, ospe, mult_a, mult_b)
            return {"action": "struggle"}

        if any(a.get("action") == "struggle" for a in legal):
            return {"action": "struggle"}

        active = state.get("active_pokemon") or {}
        asp = str(active.get("species", "")).lower()
        otypes_own = tuple(active.get("types") or ())
        mst = active.get("stats") or {}
        mstg = active.get("stat_stages") or {}
        mstatus = active.get("status")
        mhp = float(active.get("current_hp") or mst.get("hp", 100))
        mspe = mst.get("spe", 100) * _STAGE_MULT.get(mstg.get("speed", 0), 1.0) * (0.25 if mstatus == "paralysis" else 1.0)
        faster = mspe > ospe
        brn = (mstatus == "burn")
        mvs = active.get("moves") or ()

        _, inc_max = _opp_best_reply(osp, otypes, ostats, ostg, ostatus, otypes_own, mst, mstg, mult_b)

        best_m, best_sc, safe_ko = m_acts[0], -1e9, False
        for a in m_acts:
            idx = a.get("index", 0)
            if idx >= len(mvs):
                continue
            mv = mvs[idx]
            pp = mv.get("pp", 0)
            if pp <= 0:
                continue

            mid = str(mv.get("identifier", "")).lower()
            acc = (mv.get("accuracy") or 100) * 0.01
            prio = _PRIORITY.get(mid, 0)
            rec = _RECOIL.get(mid, 0.0)
            crit_mult = 1.125 if mid in _HIGH_CRIT else 1.0625

            da = _eval_move(mst, mstg, ostats, ostg, mv, otypes_own, otypes, 0.925, brn) * mult_a
            dm = _eval_move(mst, mstg, ostats, ostg, mv, otypes_own, otypes, 0.85, brn) * mult_a

            exp_dmg = da * acc * crit_mult
            guaranteed_ko = (dm >= ohp) and (acc >= 0.99)
            likely_ko = (da >= ohp)
            acts_first = (prio > 0) or (faster and prio >= 0)
            recoil_hp = min(ohp, da) * rec
            survives_recoil = (mhp - recoil_hp) > 0

            if guaranteed_ko:
                sc = 16000.0 + (pp * 0.5) - (rec * 800.0)
                if acts_first and survives_recoil:
                    safe_ko = True
                    sc += 8000.0
            elif likely_ko:
                sc = 7500.0 * acc + (3000.0 if acts_first else 0.0) - (rec * 500.0)
            else:
                sc = (exp_dmg / ohp) * 1000.0 - (recoil_hp / max(mhp, 1.0)) * 350.0
                if acc < 0.85:
                    sc *= 0.80
                if acts_first and (mhp - recoil_hp) > inc_max and (exp_dmg * 2 >= ohp):
                    sc += 350.0
                if prio > 0 and not faster:
                    sc += 260.0

            if sc > best_sc:
                best_sc = sc
                best_m = a

        if not safe_ko and s_acts and asp == "weavile" and osp == "lucario":
            bmap = {b.get("index"): b for b in (state.get("bench") or ())}
            for sa in s_acts:
                mon = bmap.get(sa.get("index"))
                if not mon or mon.get("fainted") or mon.get("hp_percent", 0.0) <= 65.0:
                    continue
                if str(mon.get("species", "")).lower() in ("garchomp", "staraptor"):
                    return sa

        return best_m
    except Exception:
        legal = state.get("legal_actions") or []
        return legal[0] if legal else {"action": "struggle"}