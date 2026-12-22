---- MODULE T ----
EXTENDS TLC, Naturals
CONSTANT P
VARIABLES pc, turn
vars == <<pc, turn>>
Init == pc = [p \in P |-> "out"] /\ turn = 0
Try(p) == pc[p] = "out" /\ pc' = [pc EXCEPT ![p] = "wait"] /\ UNCHANGED turn
Enter(p) == pc[p] = "wait" /\ (\A q \in P : pc[q] # "in") /\ pc' = [pc EXCEPT ![p] = "in"] /\ UNCHANGED turn
Leave(p) == pc[p] = "in" /\ pc' = [pc EXCEPT ![p] = "out"] /\ turn' = 1 - turn
Next == \E p \in P : Try(p) \/ Enter(p) \/ Leave(p)
Sym == Permutations(P)
Spec == Init /\ [][Next]_vars /\ (\A p \in P : WF_vars(Try(p) \/ Leave(p)) /\ SF_vars(Enter(p)))
Prop == \A p \in P : (pc[p] = "wait") ~> (pc[p] = "in")
V == [p \in P |-> pc[p]]
====
