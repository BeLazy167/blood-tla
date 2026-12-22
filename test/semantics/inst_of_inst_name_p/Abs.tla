---- MODULE Abs ----
EXTENDS Integers
VARIABLE c
Inner == INSTANCE Low WITH b <- c
P == Inner!Fair
Q == [](ENABLED Inner!Act)
R == [](Inner!Can)
T == [](ENABLED (c' = 8 /\ Inner!Set))
====
