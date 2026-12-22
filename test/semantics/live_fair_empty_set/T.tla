---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
CONSTANT Procs
VARIABLE pc
Init == pc = [p \in Procs |-> 0]
Step(p) == pc[p] < 2 /\ pc' = [pc EXCEPT ![p] = @ + 1]
Spin(p) == pc[p] = 2 /\ pc' = [pc EXCEPT ![p] = 1]
Next == \E p \in Procs : Step(p) \/ Spin(p)
Spec == Init /\ [][Next]_pc /\ \A p \in {} : WF_pc(Step(p))
P == <>(pc = [p \in Procs |-> 0])
====
