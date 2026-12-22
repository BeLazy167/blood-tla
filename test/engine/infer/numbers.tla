---- MODULE numbers ----
\* Ranges: from a guard, without an end, from a type, from a claim that is broken in the end, from a constraint.
EXTENDS Integers
VARIABLES guarded, free, signed, typed, claimed, constrained, remainder, constant
Init == /\ guarded = 0 /\ free = 3 /\ signed = 0 /\ typed = 0 /\ claimed = 0 /\ constrained = 0 /\ remainder = 0
        /\ constant = [a |-> 7, b |-> "x"].a
Next == /\ guarded' = IF guarded < 5 THEN guarded + 1 ELSE 0
        /\ free' = free + 1
        /\ signed' \in {signed - 1, signed + 1}
        /\ typed' = typed + 1
        /\ claimed' = claimed + 1
        /\ constrained' = constrained + 1
        /\ remainder' = (remainder + 5) % 3
        /\ UNCHANGED constant
Types == typed \in 0..1000
Claim == claimed < 10
Small == constrained <= 6
====
