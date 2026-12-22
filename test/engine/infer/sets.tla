---- MODULE sets ----
\* Sets: of records with different fields, filtered by a field, of sets, with more than 64 members.
EXTENDS Naturals, FiniteSets
CONSTANT P
VARIABLES msgs, chosen, groups, wide, fixed
Asks == {m \in msgs : m.type = "ask"}
Types == /\ msgs \subseteq [type : {"ask"}, from : P] \cup [type : {"answer"}, from : P, to : P]
         /\ groups \subseteq SUBSET (1..9)
Init == msgs = {} /\ chosen = {} /\ groups = {{1}, {2, 3}} /\ wide = {} /\ fixed = {"never", "changes"}
Next == \/ wide = {} /\ Cardinality(msgs) < 2 /\ \E p \in P : msgs' = msgs \cup {[type |-> "ask", from |-> p]} /\ UNCHANGED <<chosen, groups, wide, fixed>>
        \/ \E m \in Asks, p \in P \ {CHOOSE q \in P : TRUE} :
              msgs' = (msgs \ {m}) \cup {[type |-> "answer", from |-> p, to |-> m.from]} /\ chosen' = chosen \cup {m.from}
              /\ UNCHANGED <<groups, wide, fixed>>
        \/ msgs = {} /\ wide = {} /\ \E g \in groups : groups' = (groups \ {g}) \cup {{x \in {y + 1 : y \in g} : x < 10}} /\ UNCHANGED <<msgs, chosen, wide, fixed>>
        \/ msgs = {} /\ Cardinality(wide) < 1 /\ (\E n \in 1..100 : wide' = wide \cup {n}) /\ UNCHANGED <<msgs, chosen, groups, fixed>>
====
