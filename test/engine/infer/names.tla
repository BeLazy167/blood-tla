---- MODULE names ----
\* Lists: a label that no step reaches is not in them, and a primed argument that is passed on is still an assignment.
EXTENDS Naturals
CONSTANTS P, none
VARIABLES pc, owner, mixed, flag
Label(p, from, to) == pc[p] = from /\ pc' = [pc EXCEPT ![p] = to]
Give(new, p) == new = p
Pass(new, p) == Give(new, p)
Init == pc = [p \in P |-> "a"] /\ owner = none /\ mixed = none /\ flag = [n \in 1..3 |-> FALSE]
Next == \E p \in P :
  \/ Label(p, "a", "b") /\ Pass(owner', p) /\ UNCHANGED <<mixed, flag>>
  \/ Label(p, "b", "c") /\ mixed' = <<1>> /\ UNCHANGED <<owner, flag>>
  \/ Label(p, "c", "a") /\ mixed' \in {<<1, 2>>, <<2, 1>>} /\ owner' = none /\ \E n \in 2..3 : flag' = [flag EXCEPT ![n] = ~@]
  \/ Label(p, "never", "d") /\ UNCHANGED <<owner, mixed, flag>>
====
