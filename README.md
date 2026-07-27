# 🚗 Simple Car Game

A fun and interactive car game built with Python and Pygame! Navigate your car, avoid obstacles, and collect coins to increase your score and health.

## 🎮 Features

- **Dynamic Car Controls**: Move in 8 directions using Arrow Keys or WASD
- **Obstacle Avoidance**: Random obstacles spawn and move down the screen
- **Collectible Coins**: Pick up coins to gain health and score points
- **Health System**: Start with 100 health, lose 20 per obstacle hit
- **Progressive Difficulty**: Game gets harder as you level up
- **Score & Levels**: Track your score and current level
- **Pause/Resume**: Pause the game anytime with SPACE
- **Smooth 60 FPS Gameplay**: Optimized performance

## 🕹️ Controls

| Key | Action |
|-----|--------|
| **↑** or **W** | Move Up |
| **↓** or **S** | Move Down |
| **←** or **A** | Move Left |
| **→** or **D** | Move Right |
| **SPACE** | Pause/Resume |
| **R** | Restart (when game over) |
| **ESC** | Quit Game |

## 📦 Installation

### Requirements
- Python 3.6+
- Pygame

### Setup

1. Clone the repository:
```bash
git clone https://github.com/Dhanush4401V/car-game.git
cd car-game
```

2. Install Pygame:
```bash
pip install pygame
```

3. Run the game:
```bash
python car_game.py
```

## 🎯 Gameplay

### Objective
- **Survive** by avoiding obstacles
- **Collect** coins to restore health and earn bonus points
- **Score Points** by dodging obstacles and collecting coins
- **Progress** through levels as your score increases

### Scoring System
- **+10 points** for each obstacle you dodge
- **+50 points** for collecting a coin
- **Health Restoration**: Coins restore 10 health (max 100)
- **Damage**: Obstacles deal 20 damage per hit

### Difficulty Progression
- Difficulty increases every 500 points
- Obstacles spawn faster at higher levels
- Maximum challenge comes at level 10+

## 📊 Game States

### Playing
- Normal gameplay state
- Dodge obstacles and collect coins
- Watch your health bar

### Paused
- Press SPACE to pause
- Game freezes
- Press SPACE again to resume

### Game Over
- Triggered when health reaches 0
- Shows final score
- Press R to restart or ESC to quit

## 🎨 Visual Elements

- **Red Rectangle**: Your car
- **Blue Squares**: Car windows
- **Yellow Arrow**: Direction indicator
- **Dark Gray Boxes**: Obstacles
- **Yellow Circles**: Collectible coins
- **Gray Lines**: Road markings
- **Green Bar**: Health indicator

## 💡 Tips & Tricks

1. **Master Diagonal Movement**: Use arrow key combinations for smooth diagonal movement
2. **Plan Ahead**: Watch for obstacles spawning at the top
3. **Collect Coins Strategically**: Position yourself to collect coins without hitting obstacles
4. **Use Pause Wisely**: Take a break when the action gets intense
5. **Build Momentum**: Try to maintain a good rhythm to maximize your score

## 🔧 Customization

You can customize the game by editing `car_game.py`:

- **Screen Size**: Modify `SCREEN_WIDTH` and `SCREEN_HEIGHT`
- **Car Speed**: Change `self.speed` in the `Car` class
- **Difficulty**: Adjust spawn rate calculations in the `update()` method
- **Colors**: Edit the color constants at the top of the file

## 📝 Game Architecture

The game uses object-oriented design with the following classes:

- **Car**: Player character with movement and collision detection
- **Obstacle**: Enemies that move down the screen
- **Coin**: Collectibles that restore health and score points
- **Game**: Main game loop and state management

## 🐛 Known Issues

None at the moment! If you find any bugs, feel free to report them.

## 🚀 Future Enhancements

- [ ] Sound effects and background music
- [ ] Different car skins
- [ ] Power-ups (shield, speed boost, etc.)
- [ ] High score leaderboard
- [ ] Different game modes
- [ ] Mobile touch controls

## 📄 License

This project is open source and available under the MIT License.

## 👨‍💻 Author

Created by **Dhanush4401V**

---

**Enjoy the game! Happy driving! 🏎️**
