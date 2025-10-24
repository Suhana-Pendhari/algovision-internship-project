# AlgoVision - Algorithm Visualizer

A comprehensive desktop application for visualizing sorting and searching algorithms using Pygame. This educational tool provides real-time animations, step-by-step execution, and performance analysis for various algorithms.

## Features

### Core Functionality
- **Real-time Algorithm Visualization**: Watch algorithms execute step-by-step with smooth animations
- **Multiple Visualization Modes**: Bar charts, scatter plots, and circular arrangements
- **Interactive Controls**: Start, pause, reset, and randomize data
- **Speed Control**: Adjustable execution speed for better understanding
- **Data Size Control**: Test algorithms with different data sizes

### Algorithms Implemented

#### Sorting Algorithms
- **Bubble Sort**: O(n²) time complexity, O(1) space
- **Selection Sort**: O(n²) time complexity, O(1) space  
- **Insertion Sort**: O(n²) time complexity, O(1) space
- **Merge Sort**: O(n log n) time complexity, O(n) space
- **Quick Sort**: O(n log n) average, O(n²) worst case, O(log n) space
- **Heap Sort**: O(n log n) time complexity, O(1) space

#### Searching Algorithms
- **Linear Search**: O(n) time complexity, O(1) space
- **Binary Search**: O(log n) time complexity, O(1) space
- **Jump Search**: O(√n) time complexity, O(1) space
- **Interpolation Search**: O(log log n) average, O(n) worst case
- **Exponential Search**: O(log n) time complexity, O(1) space

### Advanced Features
- **Multiple Color Themes**: Dark, Neon, Nature, and Terminal themes
- **Performance Tracking**: Real-time statistics (comparisons, swaps, time)
- **Educational Information**: Algorithm complexity analysis and descriptions
- **Export Capabilities**: Save performance data to JSON/CSV
- **Sound Feedback**: Audio cues for user interactions
- **Responsive UI**: Clean, intuitive interface with proper layout management

## Installation

### Prerequisites
- Python 3.7 or higher
- pip package manager

### Setup
1. Clone or download the project files
2. Install required dependencies:
   ```bash
   pip install -r requirements.txt
   ```

### Dependencies
- `pygame>=2.1.0`: For graphics and UI
- `psutil>=5.8.0`: For memory usage tracking (optional)

## Usage

### Running the Application
```bash
python main.py
```

### Controls
- **Space**: Start/pause algorithm execution
- **R**: Reset algorithm and data
- **N**: Generate new random data
- **Mouse**: Interact with UI controls

### UI Components
- **Start Button**: Begin algorithm execution
- **Pause Button**: Pause/resume execution
- **Reset Button**: Reset to initial state
- **Randomize Button**: Generate new random data
- **Algorithm Dropdown**: Select algorithm to visualize
- **Speed Slider**: Control execution speed (1x to 10x)
- **Data Size Slider**: Adjust data size (10 to 200 elements)
- **Theme Selector**: Choose visualization theme
- **Visualization Mode**: Select display style (bars, dots, circular)

## Project Structure

```
AlgoVision/
├── main.py                 # Main application entry point
├── config.py              # Configuration constants and themes
├── requirements.txt       # Python dependencies
├── README.md             # This file
├── algorithms/
│   ├── sorting.py        # Sorting algorithm implementations
│   └── searching.py      # Searching algorithm implementations
├── visualization/
│   └── renderer.py       # Pygame rendering and visualization
├── ui/
│   ├── components.py     # UI components (buttons, sliders, etc.)
│   └── layout.py         # UI layout management
└── utils/
    ├── performance.py    # Performance tracking and benchmarking
    └── helpers.py        # Utility functions
```

## Technical Details

### Architecture
- **Modular Design**: Separated concerns with dedicated modules
- **Generator Functions**: Algorithms use Python generators for step-by-step execution
- **Event-Driven UI**: Pygame event system for responsive interactions
- **Performance Monitoring**: Real-time tracking of algorithm metrics
- **Theme System**: Configurable color schemes and visual styles

### Algorithm Implementation
- All algorithms are implemented as generator functions
- Each step yields state information for visualization
- Proper complexity analysis and educational descriptions
- Support for both sorting and searching operations

### Visualization Engine
- Multiple rendering modes (bars, dots, circular)
- Smooth animations and transitions
- Color-coded element states (comparing, swapping, sorted)
- Real-time performance statistics display

## Educational Value

This tool is designed for:
- **Computer Science Students**: Understanding algorithm behavior
- **Educators**: Teaching algorithm concepts with visual aids
- **Developers**: Comparing algorithm performance
- **Algorithm Enthusiasts**: Exploring different sorting and searching methods

## Performance Features

- **Real-time Metrics**: Track comparisons, swaps, and execution time
- **Historical Data**: Maintain performance history across sessions
- **Export Options**: Save data to JSON or CSV formats
- **Efficiency Scoring**: Calculate algorithm efficiency ratings
- **Comparison Tools**: Compare multiple algorithms side-by-side

## Customization

### Adding New Algorithms
1. Implement algorithm as a generator function in appropriate module
2. Add to algorithm registry dictionary
3. Update configuration with algorithm information
4. Add to UI dropdown options

### Creating New Themes
1. Define color scheme in `config.py`
2. Add to `THEMES` dictionary
3. Theme will automatically appear in selector

### Extending Visualization
1. Add new rendering mode to `renderer.py`
2. Update `VISUALIZATION_MODES` in config
3. Implement rendering logic in `_render_*` methods

## Troubleshooting

### Common Issues
- **Import Errors**: Ensure all files are in correct directory structure
- **Pygame Issues**: Update to latest Pygame version
- **Performance**: Reduce data size for smoother visualization
- **Memory Usage**: Close other applications if experiencing slowdowns

### System Requirements
- **Minimum**: 4GB RAM, integrated graphics
- **Recommended**: 8GB RAM, dedicated graphics card
- **OS**: Windows, macOS, or Linux with Python support

## Contributing

This project is designed to be educational and extensible. Feel free to:
- Add new algorithms
- Improve visualizations
- Enhance UI components
- Add new themes
- Optimize performance

## License

This project is provided as educational software. Feel free to use, modify, and distribute for educational purposes.

## Acknowledgments

- Pygame community for excellent graphics library
- Computer Science educators who inspired this tool
- Algorithm visualization research and best practices

---

**AlgoVision** - Making algorithms visible, understandable, and engaging!
