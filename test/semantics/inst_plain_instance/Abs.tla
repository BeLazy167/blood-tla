---- MODULE Abs ----
EXTENDS Integers
VARIABLE a
AInit == a = 0
ANext == a' = (a + 1) % 2
ASpec == AInit /\ [][ANext]_a /\ WF_a(ANext)
SSpecA == AInit /\ [][ANext]_a /\ SF_a(ANext)
====
