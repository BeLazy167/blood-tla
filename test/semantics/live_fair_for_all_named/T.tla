---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
CONSTANT Procs
VARIABLE pc
Init == pc = [p \in Procs |-> 0]
Step(p) == pc[p] < 2 /\ pc' = [pc EXCEPT ![p] = @ + 1]
Spin(p) == pc[p] = 2 /\ pc' = [pc EXCEPT ![p] = 1]
Next == \E p \in Procs : Step(p) \/ Spin(p)
Fair(p) == WF_pc(Step(p)) /\ WF_pc(Spin(p))
Liveness == \A p \in Procs : Fair(p)
Spec == Init /\ [][Next]_pc /\ Liveness
P == \A p \in Procs : []<>(pc[p] = 1)
====
