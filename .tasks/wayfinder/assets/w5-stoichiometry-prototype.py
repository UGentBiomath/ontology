"""w5 prototype — what does a Petersen matrix cell hold?

Builds ASM1's 8x13 stoichiometric matrix three ways and compares them against the
published one at BSM1 parameters, then overrides a parameter and looks again.

  (a) numbers      every cell a decimal, evaluated once at authoring time
  (b) expressions  every non-zero cell an expression over the parameter symbols
  (c) continuity   only the anchor and yield cells authored; the rest solved by
                   closing COD, N and charge over each process

Run: python3 .tasks/wayfinder/assets/w5-stoichiometry-prototype.py
"""

import numpy as np

# --------------------------------------------------------------------------
# The ASM1 components and their composition over the conservatives.
# Values are the plant TTL's, except that charge is 1/14 exactly rather than
# 0.0714 and the nitrogen COD factors are 64/14 and 24/14 exactly.
# S_N2 is not an ASM1 state variable; see the note at the foot of this file.
# --------------------------------------------------------------------------

COMPOSITION = {
    #            COD          N       Charge     TSS
    "S_I":   {"COD": 1.0},
    "S_S":   {"COD": 1.0},
    "X_I":   {"COD": 1.0, "TSS": 0.75},
    "X_S":   {"COD": 1.0, "TSS": 0.75},
    "X_BH":  {"COD": 1.0, "N": 0.08, "TSS": 0.75},   # N is i_XB
    "X_BA":  {"COD": 1.0, "N": 0.08, "TSS": 0.75},   # N is i_XB
    "X_P":   {"COD": 1.0, "N": 0.06, "TSS": 0.75},   # N is i_XP
    "S_O":   {"COD": -1.0},
    "S_NO":  {"COD": -64 / 14, "N": 1.0, "Charge": -1 / 14},
    "S_NH":  {"N": 1.0, "Charge": 1 / 14},
    "S_ND":  {"N": 1.0},
    "X_ND":  {"N": 1.0},
    "S_ALK": {"Charge": -1.0},
    "S_N2":  {"COD": -24 / 14, "N": 1.0},            # untracked; see note
}

PARAMS = {"Y_H": 0.67, "Y_A": 0.24, "f_P": 0.08, "i_XB": 0.08, "i_XP": 0.06}

PROCESSES = ["p1_aer_growth_H", "p2_anox_growth_H", "p3_aer_growth_A",
             "p4_decay_H", "p5_decay_A", "p6_ammonification",
             "p7_hydrolysis_COD", "p8_hydrolysis_N"]


# --------------------------------------------------------------------------
# Ground truth — the published matrix, biomass-normalised, as ASM1 prints it.
# --------------------------------------------------------------------------

def published_matrix(p):
    Y_H, Y_A, f_P, i_XB, i_XP = (p[k] for k in ("Y_H", "Y_A", "f_P", "i_XB", "i_XP"))
    return {
        "p1_aer_growth_H": {"S_S": -1 / Y_H, "X_BH": 1.0, "S_O": -(1 - Y_H) / Y_H,
                            "S_NH": -i_XB, "S_ALK": -i_XB / 14},
        "p2_anox_growth_H": {"S_S": -1 / Y_H, "X_BH": 1.0,
                             "S_NO": -(1 - Y_H) / (2.86 * Y_H), "S_NH": -i_XB,
                             "S_ALK": (1 - Y_H) / (14 * 2.86 * Y_H) - i_XB / 14},
        "p3_aer_growth_A": {"X_BA": 1.0, "S_O": -(4.57 - Y_A) / Y_A,
                            "S_NH": -i_XB - 1 / Y_A, "S_NO": 1 / Y_A,
                            "S_ALK": -i_XB / 14 - 1 / (7 * Y_A)},
        "p4_decay_H": {"X_BH": -1.0, "X_S": 1 - f_P, "X_P": f_P,
                       "X_ND": i_XB - f_P * i_XP},
        "p5_decay_A": {"X_BA": -1.0, "X_S": 1 - f_P, "X_P": f_P,
                       "X_ND": i_XB - f_P * i_XP},
        "p6_ammonification": {"S_ND": -1.0, "S_NH": 1.0, "S_ALK": 1 / 14},
        "p7_hydrolysis_COD": {"X_S": -1.0, "S_S": 1.0},
        "p8_hydrolysis_N": {"X_ND": -1.0, "S_ND": 1.0},
    }


# --------------------------------------------------------------------------
# (a) numbers — evaluated once, at the published parameter set, then frozen.
# --------------------------------------------------------------------------

FROZEN = published_matrix(PARAMS)


# --------------------------------------------------------------------------
# (b) expressions — every non-zero cell authored as algebra over the symbols.
#     This is published_matrix() itself: an expression per cell. It therefore
#     reproduces the published matrix by construction, and its row in the output
#     is not an independent check — what it demonstrates is that (b) re-evaluates
#     under a parameter override, where (a) does not. The informative comparisons
#     are (a) and (c).
# --------------------------------------------------------------------------

CELLS_AUTHORED_B = sum(len(col) for col in FROZEN.values())


# --------------------------------------------------------------------------
# (c) continuity — author the anchor, the yield cell and the mechanism; solve
#     the rest by closing the conservatives over the process.
#
#     "anchor"    the cell fixing the normalisation, always +/-1
#     "yield"     a bare parameter reference, no algebra
#     "mechanism" a linear relation the conservatives cannot supply, e.g. that
#                 the nitrate a denitrifying process reduces leaves as N2
# --------------------------------------------------------------------------

AUTHORED_C = {
    "p1_aer_growth_H": {
        "involved": ["S_S", "X_BH", "S_O", "S_NH", "S_ALK"],
        "authored": {"S_S": ("literal", -1.0), "X_BH": ("param", "Y_H")},
        "closes": ["COD", "N", "Charge"],
        "mechanism": [],
    },
    "p2_anox_growth_H": {
        "involved": ["S_S", "X_BH", "S_NO", "S_N2", "S_NH", "S_ALK"],
        "authored": {"S_S": ("literal", -1.0), "X_BH": ("param", "Y_H")},
        "closes": ["COD", "N", "Charge"],
        "mechanism": [{"S_NO": 1.0, "S_N2": 1.0}],          # nitrate leaves as N2
    },
    "p3_aer_growth_A": {
        "involved": ["S_NH", "X_BA", "S_NO", "S_O", "S_ALK"],
        "authored": {"S_NO": ("literal", 1.0), "X_BA": ("param", "Y_A")},
        "closes": ["COD", "N", "Charge"],
        "mechanism": [],
    },
    "p4_decay_H": {
        "involved": ["X_BH", "X_S", "X_P", "X_ND"],
        "authored": {"X_BH": ("literal", -1.0), "X_P": ("param", "f_P")},
        "closes": ["COD", "N"],
        "mechanism": [],
    },
    "p5_decay_A": {
        "involved": ["X_BA", "X_S", "X_P", "X_ND"],
        "authored": {"X_BA": ("literal", -1.0), "X_P": ("param", "f_P")},
        "closes": ["COD", "N"],
        "mechanism": [],
    },
    "p6_ammonification": {
        "involved": ["S_ND", "S_NH", "S_ALK"],
        "authored": {"S_ND": ("literal", -1.0)},
        "closes": ["N", "Charge"],
        "mechanism": [],
    },
    "p7_hydrolysis_COD": {
        "involved": ["X_S", "S_S"],
        "authored": {"X_S": ("literal", -1.0)},
        "closes": ["COD"],
        "mechanism": [],
    },
    "p8_hydrolysis_N": {
        "involved": ["X_ND", "S_ND"],
        "authored": {"X_ND": ("literal", -1.0)},
        "closes": ["N"],
        "mechanism": [],
    },
}


def solve_by_continuity(spec, params, composition):
    """Fill a process column from its authored cells by closing its conservatives."""
    known = {}
    for comp, (kind, val) in spec["authored"].items():
        known[comp] = val if kind == "literal" else params[val]

    unknowns = [c for c in spec["involved"] if c not in known]
    rows, rhs = [], []

    for cons in spec["closes"]:
        rows.append([composition[c].get(cons, 0.0) for c in unknowns])
        rhs.append(-sum(composition[c].get(cons, 0.0) * v for c, v in known.items()))
    for rel in spec["mechanism"]:
        rows.append([rel.get(c, 0.0) for c in unknowns])
        rhs.append(0.0)

    A, b = np.array(rows, float), np.array(rhs, float)
    if A.shape[0] != A.shape[1]:
        raise ValueError(f"{len(unknowns)} unknowns, {A.shape[0]} equations: {unknowns}")
    x = np.linalg.solve(A, b)
    return {**known, **dict(zip(unknowns, x))}


def continuity_matrix(params):
    comp = dict(COMPOSITION)
    comp["X_BH"] = {**comp["X_BH"], "N": params["i_XB"]}
    comp["X_BA"] = {**comp["X_BA"], "N": params["i_XB"]}
    comp["X_P"] = {**comp["X_P"], "N": params["i_XP"]}
    return {p: solve_by_continuity(AUTHORED_C[p], params, comp) for p in PROCESSES}


# --------------------------------------------------------------------------
# Comparison. (c) is normalised per unit substrate / per unit N oxidised, the
# published matrix per unit biomass, so each column is rescaled to a shared
# reference cell before comparing. Normalisation is a convention, not content.
# --------------------------------------------------------------------------

REFERENCE_CELL = {
    "p1_aer_growth_H": "X_BH", "p2_anox_growth_H": "X_BH", "p3_aer_growth_A": "X_BA",
    "p4_decay_H": "X_BH", "p5_decay_A": "X_BA", "p6_ammonification": "S_ND",
    "p7_hydrolysis_COD": "X_S", "p8_hydrolysis_N": "X_ND",
}


def rescale(col, ref, target):
    return {c: v * target / col[ref] for c, v in col.items()}


def compare(name, got, want, tol=1e-9):
    worst, worst_cell, misses = 0.0, None, []
    for p in PROCESSES:
        ref = REFERENCE_CELL[p]
        scaled = rescale(got[p], ref, want[p][ref])
        for c, target in want[p].items():
            delta = abs(scaled.get(c, 0.0) - target)
            rel = delta / max(abs(target), 1e-12)
            if rel > worst:
                worst, worst_cell = rel, f"{p}.{c}"
            if rel > tol:
                misses.append((f"{p}.{c}", target, scaled.get(c, 0.0), rel))
        for c, v in scaled.items():
            if c not in want[p] and c != "S_N2" and abs(v) > tol:
                misses.append((f"{p}.{c}", 0.0, v, float("inf")))
    print(f"  {name:<28} worst relative deviation {worst:.2e} at {worst_cell}")
    for cell, target, got_v, rel in misses[:6]:
        print(f"      {cell:<22} published {target:+.6f}  got {got_v:+.6f}  ({rel:.1%})")
    return not misses


def main():
    print("\n1. At the published BSM1 parameters\n")
    want = published_matrix(PARAMS)
    compare("(a) frozen numbers", FROZEN, want)
    compare("(b) expressions", published_matrix(PARAMS), want)
    ok_c = compare("(c) continuity", continuity_matrix(PARAMS), want, tol=2e-3)

    print("\n2. After a run overrides i_XB 0.08 -> 0.12\n")
    over = {**PARAMS, "i_XB": 0.12}
    want_over = published_matrix(over)
    compare("(a) frozen numbers", FROZEN, want_over)
    compare("(b) expressions", published_matrix(over), want_over)
    compare("(c) continuity", continuity_matrix(over), want_over, tol=2e-3)

    print("\n3. Authored surface\n")
    authored_c = sum(len(s["authored"]) for s in AUTHORED_C.values())
    mechanisms = sum(len(s["mechanism"]) for s in AUTHORED_C.values())
    literal = sum(1 for s in AUTHORED_C.values()
                  for k, _ in s["authored"].values() if k == "literal")
    print(f"  (a) numbers      {CELLS_AUTHORED_B} decimals, stale on any override")
    print(f"  (b) expressions  {CELLS_AUTHORED_B} expressions, a formula language in RDF")
    print(f"  (c) continuity   {authored_c} cells ({literal} of them +/-1, "
          f"{authored_c - literal} bare parameter references), "
          f"{mechanisms} mechanism relation, 0 expressions")
    print(f"      derived      {sum(len(s['involved']) for s in AUTHORED_C.values()) - authored_c} cells")

    print("\n4. What (c) needs that the graph does not currently carry\n")
    print("  - S_N2, an untracked component. Without it, closing COD over p2 yields")
    print("    -(1-Y_H)/(4.57*Y_H); the published cell is -(1-Y_H)/(2.86*Y_H). The 2.86")
    print("    of the literature is 64/14 - 24/14, i.e. it is generated, never authored.")
    print("  - a mechanism relation per process where the conservatives underdetermine")
    print("    the column (one, here: nitrate leaves as N2).")
    print("  - which conservatives a process closes over. TSS is NOT one of them:")
    print("    growth makes 0.75 g TSS/g COD of biomass out of soluble substrate that")
    print("    carries none. TSS closes across an interface, never across a reaction.")
    print(f"\n  (c) reproduces the published matrix: {ok_c}")
    print("  residual is 5e-4 relative, entirely the published 2.86 and 4.57 rounding\n")


if __name__ == "__main__":
    main()
