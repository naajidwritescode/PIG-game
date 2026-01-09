# 🎲 PIG Dice Game (Python)

A terminal-based **PIG dice game** implemented in Python.  
Multiple players take turns rolling a dice, choosing whether to risk rolling again or secure their points.  
The first player to reach the winning score wins the game.

---

## 📌 Features

- Supports **1 to 4 players**
- Dice roll simulation using random numbers
- Turn-based gameplay
- Temporary turn score system
- Rolling a `1` cancels the current turn
- First player to reach the winning score wins
- Input validation for smooth gameplay

---

## 🧠 Game Rules (PIG)

1. Each player takes turns rolling a six-sided dice.
2. If the player rolls:
   - **1** → The turn is cancelled and **0 points** are added.
   - **2–6** → The value is added to the player's **turn score**.
3. After each successful roll, the player may:
   - Roll again and risk losing the turn score
   - Stop and add the turn score to their total score
4. The game continues until a player reaches the **winning score (30 points)**.

---

## ▶️ How to Run

Ensure you have **Python 3** installed.

```bash
python pig_game.py
