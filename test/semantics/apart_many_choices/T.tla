---- MODULE T ----
\* Each of many entries in the code had a copy of all fairness conditions, which was too much code for the step.
EXTENDS Naturals, Sequences, FiniteSets
VARIABLES pc, log, seen, clock
vars == <<pc, log, seen, clock>>
P == 1..2
Init == pc = [p \in P |-> "idle"] /\ log = <<>> /\ seen = {} /\ clock = 0
Total(s) == Cardinality({i \in 1..Len(s) : s[i] > 2})
Write(p, n) == pc[p] = "idle" /\ Len(log) < 2 /\ log' = Append(log, n) /\ pc' = [pc EXCEPT ![p] = "wrote"] /\ UNCHANGED <<seen, clock>>
Read(p, i) == pc[p] = "wrote" /\ i <= Len(log) /\ log[i] # clock /\ seen' = seen \cup {log[i]} /\ pc' = [pc EXCEPT ![p] = "done"] /\ UNCHANGED <<log, clock>>
Tick(n) == n > clock /\ Total(log) >= clock /\ clock' = n /\ UNCHANGED <<pc, log, seen>>
Move(p) == (\E n \in 1..3 : Write(p, n)) \/ (\E i \in 1..3 : Read(p, i))
Next == (\E p \in P : Move(p)) \/ (\E n \in 1..2 : Tick(n))
Spec == Init /\ [][Next]_vars /\ (\A p \in P : WF_vars(Move(p) /\ (log # <<>> => log[Len(log)] < 9))) /\ \A n \in 1..2 : WF_vars(Tick(n))
Ends == <>(Len(log) = 2)
====
