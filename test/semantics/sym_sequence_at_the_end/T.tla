---- MODULE T ----
EXTENDS Integers, Sequences, TLC, Bags
CONSTANTS m1, m2, m3
VARIABLES mk, bg, sg, tk, sn
Procs == {m1, m2, m3}
Short(q) == IF Len(q) > 3 THEN SubSeq(q, 1, 2) ELSE q
First(q, n) == IF n \in 0..Len(q) THEN SubSeq(q, 1, n) ELSE q
\* An element of sg[m2] has one possible value and takes no bits, and the last sequence ends with its word
Init == mk = {} /\ bg = EmptyBag /\ sg = [i \in Procs |-> <<>>] /\ tk = 0 /\ sn = <<>>
A(c) == \E j \in 0..29 : sg' = sg /\ mk' = {j} /\ tk' = tk /\ UNCHANGED <<sn, bg>>
B(c) == \/ tk' = tk /\ sg' = sg /\ mk' = mk /\ bg' = 1 /\ sn' = First(Append(sn, 3), 2)
        \/ bg' = bg /\ mk' = {} /\ sg' = [sg EXCEPT ![c] = Short(Append(@, [k |-> "vote", from |-> c]))] /\ tk' = tk /\ sn' = First(Append(sn, 3), 2)
Next == A(m2) \/ B(m2)
Sym == Permutations(Procs)
====
