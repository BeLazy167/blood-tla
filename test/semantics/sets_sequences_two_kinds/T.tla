---- MODULE T ----
\* Sequences of numbers and of names in one set are an error as soon as both have one length.
EXTENDS Integers, FiniteSets, Sequences
VARIABLES q, r, x
Init == q = <<>> /\ r = <<>> /\ x = 0
All == {Append(q, i) : i \in 0..1} \cup {Append(r, i) : i \in {"a", "b"}}
Next ==
  /\ x < 4
  /\ \E v \in 0..6 : q' = Append(q, v * 50 + x) /\ r' = Append(r, IF v > 3 THEN "a" ELSE "b")
  /\ x' = IF \E s \in All : Len(s) = 7 THEN 9 ELSE x + 1
====
