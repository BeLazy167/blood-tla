---- MODULE rows ----
\* Sequences: a guard on the length, no end but one that is never reached, a constraint, and a tuple of fixed length.
EXTENDS Naturals, Sequences
VARIABLES guarded, free, bounded, pair, nothing
Init == guarded = <<>> /\ free = <<>> /\ bounded = <<>> /\ pair = <<0, "a">> /\ nothing = <<>>
Next == /\ \/ Len(guarded) < 3 /\ \E s \in {"a", "b"} : guarded' = Append(guarded, s)
           \/ guarded # <<>> /\ guarded' = Tail(guarded)
        /\ free' = IF \E n \in {Len(free)} : n > 3 THEN <<>> ELSE free \o <<pair[1] % 2>>
        /\ bounded' = Append(bounded, 1 + (pair[1] % 2))
        /\ pair' = [pair EXCEPT ![1] = (@ + 1) % 3, ![2] = IF pair[1] = 1 THEN "b" ELSE "a"]
        /\ UNCHANGED nothing
Short == Len(bounded) <= 5
====
