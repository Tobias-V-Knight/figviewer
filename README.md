# FigureViewer

**Spyder-style arrow key navigation for Matplotlib plots.**

Browse through multiple Matplotlib figures in a single window using keyboard navigation. No more cluttered desktops with dozens of plot windows!

![Python](https://img.shields.io/badge/python-3.8+-blue.svg)
![License](https://img.shields.io/badge/license-MIT-green.svg)
![Matplotlib](https://img.shields.io/badge/matplotlib-3.0+-orange.svg)

## Features

- **Single window viewer** - All plots displayed in one window
- **Keyboard navigation** - Use arrow keys to browse plots
- **Plot titles** - Track which plot you're viewing (e.g., "Plot 3/7: Residuals")
- **Non-blocking workflow** - Create all plots first, view them all at the end
- **Works anywhere** - Standard Python scripts, no IDE or notebook required

## Installation

```bash
pip install figviewer
```

Or install from source:

```bash
git clone https://github.com/YOUR_USERNAME/figviewer.git
cd figviewer
pip install .
```

## Quick Start

```python
from figviewer import FigureViewer
import matplotlib.pyplot as plt
import numpy as np

viewer = FigureViewer()

# Create your plots as usual
fig1, ax1 = plt.subplots()
ax1.plot(np.sin(np.linspace(0, 10, 100)))
ax1.set_title("Sine Wave")
viewer.add(fig1, "Sine Wave")
plt.close(fig1)

fig2, ax2 = plt.subplots()
ax2.bar(['A', 'B', 'C', 'D'], [3, 7, 2, 5])
ax2.set_title("Bar Chart")
viewer.add(fig2, "Bar Chart")
plt.close(fig2)

fig3, ax3 = plt.subplots()
ax3.scatter(np.random.randn(50), np.random.randn(50))
ax3.set_title("Scatter Plot")
viewer.add(fig3, "Scatter Plot")
plt.close(fig3)

# Open the viewer
viewer.show()
```

## Controls

| Key | Action |
|-----|--------|
| `→` (Right Arrow) | Next plot |
| `←` (Left Arrow) | Previous plot |
| `Esc` or `q` | Close viewer |

## Why FigureViewer?

When running Python scripts with multiple plots, Matplotlib opens a separate window for each figure. This quickly becomes unmanageable:

**Before (vanilla Matplotlib):**
- 10 plots = 10 windows cluttering your screen
- Hard to compare plots
- Must close each window individually

**After (with FigureViewer):**
- 10 plots = 1 window
- Arrow keys to browse
- Single Esc to close

## Integration Example

Here's how to integrate into an existing script:

```python
# Before: Multiple plt.show() calls
plt.figure()
plt.plot(x, y1)
plt.show()  # Window 1

plt.figure()
plt.plot(x, y2)
plt.show()  # Window 2

# After: Single viewer
from figviewer import FigureViewer
viewer = FigureViewer()

fig1, ax1 = plt.subplots()
ax1.plot(x, y1)
viewer.add(fig1, "Plot 1")
plt.close(fig1)

fig2, ax2 = plt.subplots()
ax2.plot(x, y2)
viewer.add(fig2, "Plot 2")
plt.close(fig2)

viewer.show()  # Single window with navigation
```

## Requirements

- Python 3.8+
- Matplotlib 3.0+

## License

MIT License - see [LICENSE](LICENSE) file.

## Contributing

Contributions welcome! Feel free to open issues or submit pull requests.
