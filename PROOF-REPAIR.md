# A proof checker that can say exactly what it checked

Four original problems ask whether an integer polynomial is always divisible by a given integer. The checker accepts **two complete methods** for a true universal claim, or an actual counterexample for a false one. It does not grade free-form mathematical prose.

Run `python proof_repair.py --case consecutive`. Type an attempt such as `{"kind":"attempt","method":"residues","values":[0,1]}`. The checker points to the first arithmetic mismatch. Type `hint` or `solution` only when wanted, and `quit` to stop. Valid methods: **residues** (submit residues for n=0,…,m−1), **differences** (submit Δᵏp(0) for k=0,…,degree), or **witness** (submit integer n). Alternate proofs in plain English may be valid too; this program makes no claim to recognize them.

**Why two certificates suffice.** If p has integer coefficients, p(n+m) ≡ p(n) mod m. A zero remainder on every residue class is therefore a proof for all integers. Alternatively the exact Newton expansion is p(n)=Σₖ Δᵏp(0) binom(n,k). For integer n, including negative n, each generalized binomial coefficient is integral. Divisibility of all forward-difference coefficients is sufficient; it is also necessary because each difference is an integer linear combination of values p(0),…,p(k). A single integer with nonzero remainder disproves a universal claim.

### Evidence, not a mastery score

`python proof_repair.py --case consecutive --session examples/proof_repair_session.json` computes a real verdict on a **scripted**, nonstudent record: the first residue attempt is rejected, one hint is requested, the new difference certificate is accepted with assistance_seen=hint, and the requested solution is recorded separately. Subsequent attempts never lose the prior help label within that session. A blank assistance record says only what appears in the provided local event history, not that someone worked independently outside it. Sessions aren't uploaded or retained by the program. For a counterexample try the strengthened modulus in `--case strengthen` before asking for the solution.

Run `python -m unittest discover -s tests -v`. Tests verify both proof styles, an independent identity on positive and negative integers, genuine and spurious counterexamples and help provenance. There are no classroom outcomes, model scores or human ratings in this experiment.
