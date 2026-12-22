---- MODULE narrowed ----
\* What a guard makes narrower only holds behind it: in Init, for a primed variable, and in \A over a set that may be
\* empty. An invariant may give a variable other fields than Init does. Far starts beyond 8 bits.
EXTENDS Integers
CONSTANTS m1, m2
VARIABLES done, state, half, top, seen, kind, mixed, far
Init == /\ done \in [1..3 -> BOOLEAN]
        /\ state = [n \in 1..3 |-> IF done[n] THEN "in" ELSE "out"]
        /\ half = "a" /\ top = -1 /\ seen = {} /\ kind = [top |-> "top"] /\ far = 300
        /\ mixed \in {[a |-> m1, b |-> 1], [a |-> 1, c |-> 1], [a |-> m2, d |-> 1], [a |-> "s", e |-> 1]}
Next == \/ /\ half' \in {"a", "b"} /\ state' = [state EXCEPT ![1] = IF half' = "a" THEN "in" ELSE "out"]
           /\ kind' = IF kind = [top |-> "top"] THEN [id |-> 1, val |-> 2] ELSE [top |-> "top"]
           /\ far' = (IF \E y \in {far} : y > 5000 THEN 300 ELSE far + far) /\ UNCHANGED <<done, top, seen, mixed>>
        \/ /\ top < 4 /\ top' = top + 1 /\ seen' = seen \cup {top'}
           /\ UNCHANGED <<done, state, half, kind, mixed, far>>
Types == /\ top \in -1..4 /\ seen \subseteq 1..4 \cup {0}
         /\ kind \in {[top |-> "top"]} \cup [id : {1}, val : {1, 2}]
Low == \A n \in seen : n <= top /\ top >= 0
====
