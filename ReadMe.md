
# Classic Snake Game

A modern implementation of the classic Snake game built with Python's Turtle graphics library. Control a snake, eat food to grow longer, and try to achieve the highest score without hitting walls or yourself!

## 🎮 Features

- **Classic Gameplay**: Control a snake that grows longer each time it eats food
- **Score Tracking**: Real-time score display with persistent high score storage
- **Collision Detection**: Game ends when snake hits walls or its own tail
- **Smooth Controls**: Responsive keyboard controls with directional constraints
- **Reset Functionality**: Game automatically resets after collisions while preserving high score

## 🛠️ Technologies Used

- Python 3.x
- Turtle Graphics Library
- File I/O for high score persistence

## 📁 Project Structure
snake-game/
│
├── main.py # Main game loop and screen setup
├── snake.py # Snake class definition and movement logic
├── food.py # Food class for spawning and respawning
├── score.py # Scoreboard class with high score tracking
├── data.txt # Persistent high score storage
├── README.md # Project documentation
└── .gitignore # Git ignore file

text

## 🎯 How to Play

1. **Run the game**: Execute `main.py` to start
2. **Controls**:
   - ⬆️ Up Arrow: Move snake up
   - ⬇️ Down Arrow: Move snake down
   - ⬅️ Left Arrow: Move snake left
   - ➡️ Right Arrow: Move snake right
   - T Key: Exit game
3. **Objective**: Eat red food circles to grow and increase your score
4. **Game Over Conditions**:
   - Hit the screen boundaries
   - Collide with your own tail

## 🚀 Installation & Setup

1. **Clone the repository**:
   ```bash
   git clone https://github.com/yourusername/snake-game.git
   cd snake-game
Ensure Python is installed:

bash
python --version
Run the game:

bash
python main.py
🎨 Customization
You can easily customize various aspects of the game:

Snake color: Modify part.color("cyan") in snake.py

Food color: Change self.color("red") in food.py

Game speed: Adjust time.sleep(0.08) in main.py

Screen size: Modify screen.setup(width=600, height=600)

High score file: Change filename in score.py (lines 8 and 19)

🏆 High Score System
The game automatically saves your highest score to data.txt. This feature:

Reads the previous high score on startup

Updates the file when you beat your personal best

Persists between game sessions

⚙️ Game Mechanics
Snake Movement: The snake moves in discrete steps (20 pixels per move)

Growth: Each food item adds one new segment to the snake

Collision Detection:

Food: 15-pixel distance threshold

Tail: 10-pixel distance threshold

Walls: Screen boundaries at ±290 pixels

🐛 Known Issues
None currently reported. If you find a bug, please open an issue!

🤝 Contributing
Contributions are welcome! Feel free to:

Fork the repository

Create a feature branch

Submit a pull request

📝 License
This project is open source and available under the MIT License.

🙏 Acknowledgments
Inspired by the classic Nokia Snake game

Built with Python's Turtle graphics module

Thanks to all contributors and testers!

📞 Contact
For questions or suggestions, please open an issue in the GitHub repository.