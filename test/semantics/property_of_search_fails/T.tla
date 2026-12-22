---- MODULE T ----
EXTENDS Integers, Bags, TLC
VARIABLES net, active, color, count
Node == 0..2
Add(b, x) == IF x \in DOMAIN b THEN [b EXCEPT ![x] = @ + 1] ELSE b @@ (x :> 1)
Drop(b, x) == IF b[x] = 1 THEN [y \in DOMAIN b \ {x} |-> b[y]] ELSE [b EXCEPT ![x] = @ - 1]
Work == [type |-> "work"]
Init == /\ net = [n \in Node |-> IF n = 0 THEN SetToBag({[type |-> "tok", q |-> 0, color |-> "black"]}) ELSE EmptyBag]
        /\ active \in [Node -> BOOLEAN] /\ color = [n \in Node |-> "black"] /\ count = [n \in Node |-> 0]
Send(i) == active[i] /\ \E j \in Node \ {i} : net' = [net EXCEPT ![j] = Add(@, Work)] /\ count' = [count EXCEPT ![i] = @ + 1] /\ UNCHANGED <<active, color>>
Take(i) == \E m \in DOMAIN net[i] : m.type = "work" /\ net' = [net EXCEPT ![i] = Drop(@, m)] /\ count' = [count EXCEPT ![i] = @ - 1]
                                    /\ active' = [active EXCEPT ![i] = TRUE] /\ color' = [color EXCEPT ![i] = "black"]
Stop(i) == active[i] /\ active' = [active EXCEPT ![i] = FALSE] /\ UNCHANGED <<net, color, count>>
Pass(i) == \E m \in DOMAIN net[i] : /\ m.type = "tok" /\ (i = 0 \/ ~active[i])
             /\ LET to == IF i = 0 THEN 2 ELSE i - 1
                    new == IF i = 0 THEN [type |-> "tok", q |-> 0, color |-> "white"] ELSE [type |-> "tok", q |-> m.q + count[i], color |-> IF color[i] = "black" THEN "black" ELSE m.color]
                IN net' = (IF m.q < 0 THEN [net EXCEPT ![i] = Drop(@, m)] ELSE [net EXCEPT ![i] = Drop(@, m), ![to] = Add(@, new)])
             /\ color' = [color EXCEPT ![i] = "white"] /\ UNCHANGED <<active, count>>
Next == \E i \in Node : Send(i) \/ Take(i) \/ Stop(i) \/ Pass(i)
Small == \A i \in Node : count[i] < 2
token == LET at == CHOOSE i \in Node : \E m \in DOMAIN net[i] : m.type = "tok"
             m == CHOOSE m \in DOMAIN net[at] : m.type = "tok"
         IN [pos |-> at, q |-> m.q, color |-> m.color]
pending == [n \in Node |-> IF Work \in DOMAIN net[n] THEN net[n][Work] ELSE 0]
AStart == token.pos = 0 /\ token' = [pos |-> 2, q |-> 0, color |-> "white"] /\ color' = [color EXCEPT ![0] = "white"] /\ UNCHANGED <<active, count, pending>>
APass(i) == /\ ~active[i] /\ token.pos = i /\ token' = [pos |-> token.pos - 1, q |-> token.q + count[i], color |-> IF color[i] = "black" THEN "black" ELSE token.color]
            /\ color' = [color EXCEPT ![i] = "white"] /\ UNCHANGED <<active, count, pending>>
ASend(i) == active[i] /\ count' = [count EXCEPT ![i] = @ + 1] /\ (\E j \in Node \ {i} : pending' = [pending EXCEPT ![j] = @ + 1]) /\ UNCHANGED <<active, color, token>>
ATake(i) == pending[i] > 0 /\ pending' = [pending EXCEPT ![i] = @ - 1] /\ count' = [count EXCEPT ![i] = @ - 1] /\ color' = [color EXCEPT ![i] = "black"] /\ active' = [active EXCEPT ![i] = TRUE] /\ UNCHANGED token
AStop(i) == active[i] /\ active' = [active EXCEPT ![i] = FALSE] /\ UNCHANGED <<color, count, pending, token>>
ANext == AStart \/ (\E i \in Node \ {0} : APass(i)) \/ \E i \in Node : ASend(i) \/ ATake(i) \/ AStop(i)
Prop == [][ANext]_<<token, pending, active, color, count>>
====
