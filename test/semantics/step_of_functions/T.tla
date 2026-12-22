---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
CONSTANT Procs
VARIABLE pc
Init == pc = [p \in Procs |-> 0]
Step(p) == pc[p] < 2 /\ pc' = [pc EXCEPT ![p] = @ + 1]
Spin(p) == pc[p] = 2 /\ pc' = [pc EXCEPT ![p] = 1]
Next == \E p \in Procs : Step(p) \/ Spin(p)
Spec == Init /\ [][Next]_pc
P == [][\E p \in Procs : pc' = [pc EXCEPT ![p] = pc'[p]]]_pc
Q == [][pc' # [p \in Procs |-> 2]]_pc
====
