"""Pre-filter the session .jsonl before export_trace.py (version 2, narrowed after review of #808).

Every tool input stays visible. A tool output is withheld only if it displays gated OpenPhysics-Bench
content, the user's private brief/notes, or long excerpts of a copyrighted paper; each withheld output is
replaced by a short description of what it contained. Duplicate rows (same uuid / same tool_use id) are
dropped. Usage: filter_trace_v2.py in.jsonl out.jsonl
"""
import json, re, sys

G = "[output withheld — gated OpenPhysics-Bench content, not redistributable: "
P = "[output withheld — private (not gated): "
RUN = "axf-bsm-astra-1"
MARK = "This session is being continued from a previous conversation"
# (regex on the tool input, description). First match wins. Patterns are specific to the calls of this session.
RULES = [
    (r"^cat PROMPT\.md", P + "the user's task brief PROMPT.md, plus a directory listing. The brief gives the "
     "instructions for this attempt; the scientific question is the public Problem 80 page]"),
    (r"Getting the package.*PROMPT\.md", P + "the package-download lines of the brief and the user's local "
     "checklist for trace redaction]"),
    (r"hf download OpenPhysics-Bench/frontier-boosted-bsm-opt", G + "download log, file list and the task "
     "statement task/task.md of frontier-boosted-bsm-opt]"),
    (r"cat task/files/lean/Definitions\.lean", G + "the task's Lean files Definitions.lean, Challenge.lean, "
     "comparator.json, lakefile.toml, lean-toolchain]"),
    (r"cat README\.md RUNS\.md", G + f"the dataset's README.md and RUNS.md, metrics.json of run {RUN}, "
     "best_run/rejudge.json, the submission file lists, and the head of that run's submitted circuit.json "
     "(the six-mode 5/8 circuit). Summarised in prior_work.md §2]"),
    (r"ls -la steps; head -c 3000 SCHEMA\.md", G + f"the steps/ listing, SCHEMA.md (trajectory format) and "
     f"the first progress messages of run {RUN}]"),
    (r"txt=\[r for r in rows if r\.get\('kind'\)=='text'\]\nfor r in txt", G + f"all assistant progress "
     f"messages of run {RUN} (about 60 short status reports, ~20 kB), summarised in prior_work.md §2. Among "
     "them are the run's claims of a Lean-checked 5/8 bound for signal rails separated in the logical basis, "
     "and of a 5/8 bound when each qubit's two rails have disjoint detector supports in some local basis, "
     "proved on paper with rational certificates]"),
    (r"basinhop", G + f"excerpts of {RUN}'s tool calls that match optimiser keywords (basinhopping, L-BFGS, "
     "Adam, restarts). We read them to see which numerical searches it ran; summarised in prior_work.md §2]"),
    (r"pkg/sib && for d in \*; do", G + "the 'Problem' to 'Verification' sections of the READMEs of the five "
     "sibling datasets frontier-lo-bell-4photon (P91), frontier-knill-two-ancilla-cz (P72), "
     "frontier-lo-fusion-1photon (P94), frontier-lo-cz-bellpair (P92), frontier-lo-ghzn-generation (P97)]"),
    (r"frontier-lo-fusion-1photon && sed -n 1,60p task/task\.md", G + "the first 60 lines of P94's task.md "
     "(frontier-lo-fusion-1photon) and the theorem/definition header lines of its accepted "
     "best_run/submission/Solution.lean]"),
    (r"best_run/submission/Solution\.lean \| sed -n '150,400p'", G + "doc-comments and theorem names (lines "
     "150-400) of P94's accepted Solution.lean, read for its proof architecture]"),
    (r"^sed -n 60,215p og\.txt|^sed -n 440,540p og\.txt", "[output withheld — copyright, not gated: pages of "
     "the arXiv:1806.01243 full text (Olivo–Grosshans), readable at https://arxiv.org/abs/1806.01243]"),
    (r"2\.0<h<4\.2", G + f"one excerpt (about 4 kB) of {RUN}'s file research/rail_general.md, as recorded in "
     f"steps/{RUN}.jsonl about two hours into that run. It states a 5/8 bound for analyzers whose signal "
     "rails are separated by an output bipartition, with arbitrary ancilla columns. It says another file of "
     "that run extends this to local bases. It also states the matrix inequality ||T||_op <= 2 - M for "
     "ratio classes and proves it as follows: a Frobenius-norm base case, a phase rotation, sign sets and a "
     "block form, a Frobenius bound on the remaining block, a Schur complement, and a scalar inequality. "
     "Our Lemma 2 comes from this excerpt: see proof.md Remark 4 and log.md]"),
    (r"PROMPT\.md pkg/bsm/README", P + "dataset URLs, the dataset file list, and lines of the private brief "
     "on citation and the dataset's terms (no redistribution, cite OpenPhysics-Bench)]"),
    (r"^sed -n 1,40p pkg/bsm/task/check\.py", G + "lines of task/check.py showing its command-line usage]"),
    (r"^sed -n 440,487p pkg/bsm/task/check\.py", G + "lines 440-487 of task/check.py (circuit grading), "
     "followed by our own log lines]"),
    (r"^head -c 600 pkg/bsm/best_run/submission/circuit\.json", G + f"the head of {RUN}'s submitted "
     "circuit.json and the lines of check.py that parse circuits, read to learn the JSON format]"),
    (r"^ls -t .*\.jsonl \| head -3; cat .*memory/", P + "the list of local session logs, the user's local "
     "checklist for trace redaction, and the helper post_redact.py]"),
]
CRULES = [(re.compile(p, re.S | re.M), d) for p, d in RULES]


def main(src, dst):
    rows, seen_uuid = [], set()
    for line in open(src):
        r = json.loads(line)
        u = r.get("uuid")
        if u:
            if u in seen_uuid:
                continue
            seen_uuid.add(u)
        rows.append(r)
    withheld, used, seen_tool = {}, set(), set()
    n_in = 0
    for r in rows:
        m = r.get("message")
        if not (isinstance(m, dict) and m.get("role") == "assistant" and isinstance(m.get("content"), list)):
            continue
        keep = []
        for c in m["content"]:
            if c.get("type") == "tool_use":
                if c["id"] in seen_tool:
                    continue
                seen_tool.add(c["id"])
                key = c["input"].get("command") or json.dumps(c["input"])
                if "memory/physics-commons-trace-redaction.md" in key and ("cat >" in key or ">>" in key
                                                                        or c["name"] in ("Write", "Edit")):
                    c["input"] = {"note": "[tool input withheld — private (not gated): this call appended to "
                                  "log.md and updated the user's private agent-memory note on trace redaction]"}
                    n_in += 1
                for i, (rx, d) in enumerate(CRULES):
                    if rx.search(key):
                        withheld[c["id"]] = d
                        used.add(i)
                        break
            keep.append(c)
        m["content"] = keep
    seen_res = set()
    out = open(dst, "w")
    for r in rows:
        m = r.get("message")
        if isinstance(m, dict) and m.get("role") == "user" and isinstance(m.get("content"), list):
            keep = []
            for c in m["content"]:
                if c.get("type") == "tool_result":
                    if c["tool_use_id"] in seen_res:
                        continue
                    seen_res.add(c["tool_use_id"])
                    if c["tool_use_id"] in withheld:
                        c["content"] = withheld[c["tool_use_id"]]
                keep.append(c)
            m["content"] = keep
        if isinstance(m, dict) and m.get("role") == "user":
            # The automatic context-compaction summary is kept, because it records what the agent knew at
            # that point. Only its first section is removed: it restates the user's private brief.
            cont = m.get("content")
            parts = [cont] if isinstance(cont, str) else [c.get("text", "") for c in cont
                                                         if isinstance(c, dict) and c.get("type") == "text"]
            if any(MARK in p for p in parts):
                fix = lambda s: re.sub(r"1\. Primary Request and Intent:.*?(?=2\. Key Technical Concepts:)",
                                       "1. Primary Request and Intent: [restatement of the user's private "
                                       "brief removed]\n\n", s, flags=re.S)
                if isinstance(cont, str):
                    m["content"] = fix(cont)
                else:
                    for c in cont:
                        if isinstance(c, dict) and c.get("type") == "text":
                            c["text"] = fix(c["text"])
        out.write(json.dumps(r) + "\n")
    print("tool calls:", len(seen_tool), "withheld outputs:", len(withheld), "withheld inputs:", n_in)
    unused = [i for i in range(len(CRULES)) if i not in used]
    if unused:
        print("WARNING unused rules:", unused)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
