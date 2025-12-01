
<div align="center"><img src="assets\Logo.png" width="45%" alt="Buckshot Logo"/>
<h1>Buckshot Terminal</h1>
</div>

Inspired by the viral indie hit, **Buckshot Terminal** is a CLI (Command Line Interface) recreation of the tense horror game.

This project removes graphics to focus purely on probability, nerves, and logic. Written entirely in Python, it features a semi-intelligent AI opponent ("The Dealer"), and a dynamic ammunition system.

## Installation & Setup

**Clone the repository**

```bash
git clone https://github.com/MarceloAntonio/Buckshot-Terminal
````

**Enter directory**

```bash
cd Buckshot-Terminal
```

### Execution

Since this game relies only on standard Python libraries (`random`, `sys`, `time`, `os`), no `pip` installation is required. Just run it with Python 3.

```bash
python BuckshotTerminal.py
```

-----

## Gameplay Guide

### 1\. The Setup (Reloading)

At the start of each round (or when the chamber is empty), the Dealer loads the shotgun with a random sequence of **Live (True)** and **Blank (False)** shells.

  * **Live:** Deals 1 damage.
  * **Blank:** Deals no damage.

The game will show the total count of each type before shuffling them into the chamber.

### 2\. Your Turn

You must make a choice based on probability and memory.

```text
1 - Shoot self (Risk)
2 - Shoot Dealer (Attack)
```

### 3\. The Rules

  * **Shoot Dealer:**
      * If **Live**: Dealer takes damage. Turn passes to the Dealer.
      * If **Blank**: No damage. Turn passes to the Dealer.
  * **Shoot Self:**
      * If **Live**: You take damage. Turn passes to the Dealer.
      * If **Blank**: No damage. **You keep your turn** (Risk/Reward mechanic).

### 4\. Game Over

Both you and the Dealer start with **X Lives**. The last one standing wins.

-----

## The AI Logic ("The Dealer")

The opponent is not just random. The `DealerTurn()` function implements a basic probabilistic AI designed to pressure the player:

1.  **Thinking Phase:** The AI mimics thinking time using `sleep()`.
2.  **Probability Check:** The AI counts the remaining shells in the global `chamber` list.
      * If there are **more Live rounds than Blanks**, the AI will play aggressively and shoot the **Player**.
      * If the odds are unclear or favorable for a risk, it may choose randomly between shooting you or testing a shot on itself.

-----

## Controls

| Key | Action | Strategic Value |
| :--- | :--- | :--- |
| `1` | **Shoot Self** | High Risk. If successful (Blank), you get a free turn to cycle the chamber. |
| `2` | **Shoot Dealer** | Standard Attack. Passes the turn regardless of the outcome. |

-----

## Code Structure

The project was built with modularity in mind:

  * **`LoadAmmo()`**: Handles the RNG (Random Number Generation) of the ammo list.
  * **`Clean()`**: Detects the Operating System (`nt` for Windows, `posix` for Linux/Mac) and executes the correct clear command (`cls` or `clear`).
  * **`ShootSelf()` / `Shoot()`**: Separate logic handlers for self-inflicted shots versus offensive shots to correctly handle the "turn retention" rule.

-----

## Disclaimer

> **FOR ENTERTAINMENT PURPOSES ONLY.**
>
> This is a text-based simulation game involving themes of Russian Roulette. It is a work of fiction designed for logic and probability challenges. **Do not attempt to recreate these actions in real life.**
