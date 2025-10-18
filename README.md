
# 🎨 Art Dealer Game

Welcome to the **Art Dealer Game**, a fun and interactive simulation designed to help **K-8 students** learn about **computation, computational thinking, math concepts, and computer science** while playing with a deck of cards.

This game lets students play the role of a gallery owner trying to discover what kind of “paintings” (cards) an art dealer wants to buy!

---

## 🚀 Features
✅ Three levels of difficulty:
- **K–2 (Simple patterns):** color and suit-based patterns (e.g., “all red cards,” “all hearts”).
- **3–5 (Moderate patterns):** numeric and small data patterns (e.g., “cards add to 9,” “all face cards”).
- **6–8 (Complex patterns):** poker-style combinations and big data reasoning (e.g., “flush,” “straight”).

✅ Engaging visuals with real playing cards.  
✅ Audio feedback: background music, button clicks, and win/lose sounds.  
✅ Balloon animations when you win! 🎈  
✅ Designed for two students to work together on one screen.  
✅ Robust usability for younger users (resists random clicks and errors).  

---

## 🖥 Requirements
To run the game:  
- Python 3.8+  
- Pygame library (`pip install pygame`)  
- Windows for EXE version (standalone, no Python needed)  

---

## 📦 How to Run (Python version)
1. Install requirements:  
   ```bash
   pip install pygame
   ```
2. Run the game:  
   ```bash
   python main.py
   ```

---

## 📂 Project Structure
```
art_dealer_game/
├── main.py               # Main game logic
├── ui.py                 # User interface helpers (buttons, etc.)
├── dealer_logic.py       # Patterns and card checking logic
├── assets/
│   ├── cards/            # All playing card images
│   ├── sounds/           # Background music and sound effects
│   └── images/balloons/  # Balloon images for animations
├── README.md             # This file
└── dist/                 # (optional) EXE build for Windows
```

---

## 🎮 How to Play
1. Choose your level: K–2, 3–5, or 6–8.  
2. Lay out 4 cards from the deck.  
3. Observe which cards the art dealer “buys” (if they match a secret pattern).  
4. Try to guess the dealer’s pattern from the provided list.  
5. You get **3 guesses** per round.  
6. Win the game and watch balloons fly across the screen! 🎈  

---


---

## 🏆 Extra Features
- Optional multiplayer for grades 6-8.  
- Customizable sounds and card themes.  
- Robust error handling for young users.  

---

## 🎯 Submission-ready
This project includes:  
✅ A full design document (SRS)  
✅ User’s guide (this README)  
✅ EXE build for Windows  

---

**Enjoy learning and playing! 🎉**
