# 06 - Router Chains (Rule-Based Routing)

## Goal

Learn how to route user input to different AI pipelines based on conditions.

---

## Concept

A router decides **which chain should handle the user request**.

In this demo, routing is done using simple conditions (if-else).

---

## Architecture

User Input
   ↓
Condition (if-else)
   ↓
 ┌───────────────┬───────────────┐
 │               │
Explain Chain    Code Chain
 │               │
Response        Response

---

## Implementation Logic

- If user input contains "code" or "python" → use Code Chain  
- Otherwise → use Explanation Chain  

---

## Example

### Input:
What is an AI agent?

→ Routed to Explanation Chain

---

### Input:
Write python code for factorial

→ Routed to Code Chain

---

## Key Learning

- Routing is an important concept in AI systems  
- This implementation is **rule-based routing**  
- Decision logic is written manually by the developer  

---

## Limitation

- Not flexible  
- Cannot understand complex queries  
- Depends only on keyword matching  

Example failure:

Input: "How to implement sorting algorithm?"  
→ Should go to coding, but may fail  

---

## Next Step

Replace rule-based routing with **LLM-based routing** where AI decides the correct chain dynamically.

---

## Interview Note

Routing in AI systems determines which pipeline or tool should process a given input.  
It can be rule-based or LLM-based.