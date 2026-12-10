"""Blind the archived synthetic-learner pilot and summarize two independent rating files, offline."""
import argparse
from collections import Counter
from fractions import Fraction
import hashlib
import json
from pathlib import Path
from scripts.replay_case import DATA

RUBRIC="condition-v1"
ALLOWED=("met","not_met","cannot_judge")


def canonical(value):
    return json.dumps(value,sort_keys=True,ensure_ascii=True,allow_nan=False,separators=(",",":"))


def decode(text):
    def check(items):
        out={}
        for k,v in items:
            if k in out: raise ValueError(f"duplicate JSON key: {k!r}")
            out[k]=v
        return out
    return json.loads(text,object_pairs_hook=check,parse_constant=lambda _: (_ for _ in ()).throw(ValueError("nonfinite JSON")))


def packet(pilot,seed):
    if type(seed) is not str or not seed: raise ValueError("nonempty session seed required")
    seen=set(); rows=[]
    for c in pilot["cases"]:
        if c["id"] in seen: raise ValueError("duplicate archived ID")
        seen.add(c["id"])
        token=hashlib.sha256((seed+"\0"+c["id"]).encode()).hexdigest()[:16]
        row={"code":token,"request":c["learner_request"],"reply":c["assistant_response"],"condition":c["criterion"]}
        if not all(isinstance(v,str) and v for v in row.values()): raise ValueError("invalid case")
        rows.append(row)
    rows.sort(key=lambda r:r["code"])
    if len({r["code"] for r in rows})!=len(rows):raise ValueError("code collision; use another seed")
    payload={"version":1,"rubric":RUBRIC,"model_id":None,"cases":rows}
    payload["packet_id"]=hashlib.sha256(canonical(payload).encode()).hexdigest()
    return payload


def template(pack):
    return {"packet_id":pack["packet_id"],"rubric":RUBRIC,"ratings":{r["code"]:None for r in pack["cases"]}}


def ratings(pack,record):
    blank=template(pack)
    if type(record) is not dict or set(record)!=set(blank) or record["packet_id"]!=blank["packet_id"] or record["rubric"]!=RUBRIC:
        raise ValueError("wrong packet or rubric")
    r=record["ratings"]
    if type(r) is not dict or set(r)!=set(blank["ratings"]):raise ValueError("rating keys must cover the packet exactly")
    if any(v is not None and v not in ALLOWED for v in r.values()):raise ValueError("unknown rating")
    return r


def compare(pack,one,two):
    a,b=ratings(pack,one),ratings(pack,two)
    used=[(a[k],b[k]) for k in sorted(a) if a[k] in ALLOWED[:2] and b[k] in ALLOWED[:2]]
    n=len(used); observed=expected=kappa=None
    if n:
        observed=Fraction(sum(i==j for i,j in used),n)
        ac=Counter(i for i,j in used);bc=Counter(j for i,j in used)
        expected=Fraction(sum(ac[x]*bc[x] for x in ALLOWED[:2]),n*n)
        if expected!=1:kappa=(observed-expected)/(1-expected)
    return {"packet_id":pack["packet_id"],"total":len(a),"paired_binary":n,"excluded":len(a)-n,
            "both_met":sum(i==j=="met" for i,j in used),"both_not_met":sum(i==j=="not_met" for i,j in used),
            "observed_agreement":None if observed is None else str(observed),
            "expected_agreement":None if expected is None else str(expected),"cohen_kappa":None if kappa is None else str(kappa)}


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("action",choices=("packet","template","compare"))
    ap.add_argument("ratings",nargs="*",type=Path)
    ap.add_argument("--seed",default="pilot-r1")
    ap.add_argument("--out",type=Path,help="new UTF-8 JSON file; existing paths are never overwritten")
    args=ap.parse_args()
    try:
        pack=packet(decode(DATA.read_text(encoding="utf8")),args.seed)
        if args.action=="compare":
            if len(args.ratings)!=2: raise ValueError("supply two rating files")
            result=compare(pack,*[decode(f.read_text(encoding="utf-8-sig")) for f in args.ratings])
        else:
            if args.ratings:raise ValueError("rating files only apply to compare")
            result=pack if args.action=="packet" else template(pack)
        content=json.dumps(result,ensure_ascii=True,allow_nan=False,indent=2,sort_keys=True)+"\n"
        if args.out:
            with args.out.open("x",encoding="utf8",newline="\n") as f:f.write(content)
        else:print(content,end="")
    except (KeyError,TypeError,OSError,ValueError) as e:ap.exit(2,f"{e}\n")
if __name__=="__main__":main()
