---- MODULE Part ----
EXTENDS TLC
VARIABLE v
D == IF PrintT(<<v>>) THEN 1 ELSE 2
====
