"""Run: python -m evaluation.evaluate [retrieval|agent|all]"""
import json
import os
import sys
import time
from datetime import date
from pathlib import Path

from .cases import AGENT, RETRIEVAL
from .metrics import args_match, reciprocal_rank, tools_match, ungrounded

OUT = Path(__file__).parent


def mean(values) -> float:
    values = list(values)
    return sum(values) / len(values) if values else 0.0


def eval_retrieval() -> dict:
    from src.rag import retrieve_places
    ranks = []
    for city, query, gold in RETRIEVAL:
        names = [hit.split(" (")[0] for hit in retrieve_places(city, query, k=3)]
        ranks.append(reciprocal_rank(names, gold))
    return {"queries": len(ranks),
            "hit_at_1": mean(r == 1 for r in ranks), "mrr_at_3": mean(ranks),
            # Each city has 3 places, so this is what random ordering would score
            "random_hit_at_1": 1 / 3, "random_mrr_at_3": (1 + 1 / 2 + 1 / 3) / 3}


def eval_agent(pause: float = 20) -> dict:
    from src.agent import MODEL, build_agent
    agent = build_agent(os.environ["GROQ_API_KEY"])
    rows = []
    for case in AGENT:
        start = time.perf_counter()
        try:
            msgs = agent.invoke({"messages": [("user", case["query"])]},
                                {"recursion_limit": 20})["messages"]
        except Exception as e:
            rows.append({"query": case["query"], "error": str(e)})
        else:
            calls = [c for m in msgs for c in getattr(m, "tool_calls", [])]
            output = " ".join(str(m.content) for m in msgs if m.type == "tool")
            rows.append({
                "query": case["query"],
                "tools_ok": tools_match(case["tools"], calls),
                "args_ok": args_match(case["tools"], calls) if case["tools"] else None,
                "ungrounded": sorted(ungrounded(str(msgs[-1].content), output)),
                "seconds": round(time.perf_counter() - start, 2),
                "tokens": sum((getattr(m, "usage_metadata", None) or {}).get("total_tokens", 0)
                              for m in msgs),
                "answer": msgs[-1].content,
            })
        print(f"done: {case['query']}")
        time.sleep(pause)  # stay within rate limits; not counted in latency

    ok = [r for r in rows if "error" not in r]
    summary = {"model": MODEL, "cases": len(rows), "errors": len(rows) - len(ok)}
    if ok:
        summary |= {
            "tool_selection_accuracy": mean(r["tools_ok"] for r in ok),
            "argument_accuracy": mean(r["args_ok"] for r in ok if r["args_ok"] is not None),
            "grounded_answer_rate": mean(not r["ungrounded"] for r in ok),
            "mean_latency_s": mean(r["seconds"] for r in ok),
            "mean_tokens": mean(r["tokens"] for r in ok),
        }
    return {"summary": summary, "cases": rows}


if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else "all"
    results = {"date": str(date.today())}
    if mode in ("retrieval", "all"):
        results["retrieval"] = eval_retrieval()
        print(json.dumps(results["retrieval"], indent=2))
    if mode in ("agent", "all"):
        results["agent"] = eval_agent()
        print(json.dumps(results["agent"]["summary"], indent=2))
    path = OUT / f"results_{mode}.json"
    path.write_text(json.dumps(results, indent=2), encoding="utf-8")
    print(f"Saved {path}")
