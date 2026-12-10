"""Offline proof repair for universal integer-polynomial divisibility claims."""
import argparse
import json
from math import comb
from pathlib import Path

CASES={
    "consecutive":{"a":[0,-1,1],"m":2,"claim":"For every integer n, 2 divides n^2 - n."},
    "cubic":{"a":[0,-1,0,1],"m":3,"claim":"For every integer n, 3 divides n^3 - n."},
    "strengthen":{"a":[0,-1,1],"m":4,"claim":"For every integer n, 4 divides n^2 - n."},
    "square-plus-one":{"a":[1,0,1],"m":3,"claim":"For every integer n, 3 divides n^2 + 1."},
}

def poly(a,n):
    v=0
    for k in reversed(a):v=v*n+k
    return v

def differences(a):
    seq=[poly(a,n) for n in range(len(a))]
    out=[]
    while seq:
        out.append(seq[0])
        seq=[y-x for x,y in zip(seq,seq[1:])]
    return out

def check(c,attempt):
    a,m=c["a"],c["m"]
    if not isinstance(attempt,dict): raise ValueError("attempt must be an object")
    method=attempt.get("method")
    if method=="witness":
        n=attempt.get("n")
        if type(n) is not int or abs(n)>1_000_000: raise ValueError("bounded integer witness required")
        if poly(a,n)%m:
            return True,f"Counterexample verified at n={n}."
        return False,"This integer satisfies the divisibility claim; it does not refute it."
    ref=([poly(a,r)%m for r in range(m)] if method=="residues" else differences(a) if method=="differences" else None)
    if ref is None: raise ValueError("method must be residues, differences, or witness")
    xs=attempt.get("values")
    if type(xs) is not list or len(xs)!=len(ref) or any(type(x) is not int for x in xs):
        return False,f"Supply exactly {len(ref)} integer entries in order for this method."
    for i,(got,want) in enumerate(zip(xs,ref)):
        if got!=want:return False,f"Check entry {i}; the claimed value does not match this polynomial."
    if any(x%m for x in ref):
        return False,"The arithmetic checks, but it does not establish divisibility for every integer."
    if method=="residues":return True,"Proof accepted: all residue classes are covered and an integer polynomial respects congruence."
    return True,"Proof accepted: every coefficient of the Newton binomial expansion is divisible by the modulus."

def replay(case_id,events):
    if case_id not in CASES:raise ValueError("unknown case")
    if type(events) is not list or len(events)>40:raise ValueError("use a list of up to 40 events")
    c=CASES[case_id];assist="none";out=[]; prior={"corrective":0,"confirming":0}
    for event in events:
        if type(event) is not dict:raise ValueError("event must be an object")
        kind=event.get("kind")
        if kind=="hint":
            if assist in ("none","feedback"):assist="hint"
            out.append({"event":"hint","text":"Test the statement on complete congruence classes, not an arbitrary handful of examples."})
        elif kind=="solution":
            assist="solution"
            m=c["m"]; vals=[poly(c["a"],i)%m for i in range(m)]
            if any(vals):
                i=next(i for i,v in enumerate(vals) if v)
                msg=f"False: at n={i}, the remainder is {vals[i]} modulo {m}."
            else:msg=f"True: residues 0 through {m-1} give remainders {vals}. Polynomial evaluation respects congruence."
            out.append({"event":"requested solution","text":msg})
        elif kind=="attempt":
            ok,msg=check(c,event)
            out.append({"event":"attempt","accepted":ok,"assistance_seen":assist,
                        "prior_attempt_feedback":prior.copy(),"text":msg})
            prior["confirming" if ok else "corrective"]+=1
            if assist=="none":assist="feedback"
        else:raise ValueError("unknown event")
    return {"case":case_id,"claim":c["claim"],"record":out}

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--case",choices=CASES,default="consecutive")
    ap.add_argument("--session",type=Path,help="read an ordered JSON list of events; otherwise run an interactive exercise")
    args=ap.parse_args()
    try:
        if args.session:
            print(json.dumps(replay(args.case,json.loads(args.session.read_text(encoding="utf8"))),indent=2,ensure_ascii=True))
            return
        print(CASES[args.case]["claim"]);print("Enter one JSON attempt, 'hint', 'solution', or 'quit'.")
        history=[]
        while len(history)<40:
            try:s=input("> ").strip()
            except EOFError:break
            if s=="quit":break
            event={"kind":s} if s in ("hint","solution") else json.loads(s)
            result=replay(args.case,history+[event]);history.append(event)
            print(json.dumps(result["record"][-1],ensure_ascii=True))
    except (OSError,TypeError,ValueError) as e:ap.exit(2,str(e)+"\n")
if __name__=="__main__":main()
