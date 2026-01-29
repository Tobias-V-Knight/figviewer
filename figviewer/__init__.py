"""
FigureViewer - Spyder-style arrow key navigation for Matplotlib plots.

Usage:
    from figviewer import FigureViewer
    import matplotlib.pyplot as plt

    viewer = FigureViewer()

    # Create your plots
    fig1, ax1 = plt.subplots()
    ax1.plot([1, 2, 3], [1, 4, 9])
    ax1.set_title("Quadratic")
    viewer.add(fig1, "Quadratic Plot")
    plt.close(fig1)

    fig2, ax2 = plt.subplots()
    ax2.bar(['A', 'B', 'C'], [3, 7, 2])
    viewer.add(fig2, "Bar Chart")
    plt.close(fig2)

    # Open the viewer
    viewer.show()

Controls:
    Right arrow  → next plot
    Left arrow   ← previous plot
    Escape / q   → close viewer
"""

import io
import matplotlib.pyplot as plt

__version__ = "1.0.0"
__all__ = ["FigureViewer"]


class FigureViewer:
    """
    Collects Matplotlib figures and displays them one at a time.
    Navigate with Left/Right arrow keys, close with Escape or 'q'.
    """

    def __init__(self):
        self.figures = []
        self.titles = []

    def add(self, fig, title=""):
        """
        Add a figure to the viewer.
        
        Parameters
        ----------
        fig : matplotlib.figure.Figure
            The figure to add.
        title : str, optional
            A short title/description for navigation display.
        """
        self.figures.append(fig)
        self.titles.append(title)

    def __len__(self):
        return len(self.figures)

    def show(self):
        """Open the viewer window and enable keyboard navigation."""
        if not self.figures:
            print("FigureViewer: No figures to display.")
            return

        self._index = 0
        self._total = len(self.figures)

        # Create viewer figure
        self._viewer_fig, self._viewer_ax = plt.subplots(figsize=(10, 7))
        self._viewer_fig.canvas.manager.set_window_title(
            "Figure Viewer (←/→ navigate, Esc/q close)"
        )

        # Connect key press event
        self._cid = self._viewer_fig.canvas.mpl_connect(
            "key_press_event", self._on_key
        )

        # Display first figure
        self._render_current()
        
        print(f"FigureViewer: Showing {self._total} plots. Use ←/→ to navigate, Esc/q to close.")
        plt.show()

    def _render_current(self):
        """Render the current figure onto the viewer canvas."""
        self._viewer_ax.clear()
        self._viewer_ax.axis("off")

        # Get the current source figure
        src_fig = self.figures[self._index]
        src_title = self.titles[self._index]

        # Copy source figure content to viewer by saving/loading as image
        buf = io.BytesIO()
        src_fig.savefig(buf, format="png", dpi=100, bbox_inches="tight")
        buf.seek(0)

        # Load and display
        img = plt.imread(buf)
        buf.close()

        self._viewer_ax.imshow(img)

        # Update suptitle with navigation info
        nav_title = f"Plot {self._index + 1}/{self._total}"
        if src_title:
            nav_title += f": {src_title}"
        nav_title += "\n[← prev] [→ next] [Esc/q close]"
        self._viewer_fig.suptitle(nav_title, fontsize=11, fontweight="bold")

        self._viewer_fig.canvas.draw_idle()

    def _on_key(self, event):
        """Handle key press events for navigation."""
        if event.key == "right":
            self._index = (self._index + 1) % self._total
            self._render_current()
        elif event.key == "left":
            self._index = (self._index - 1) % self._total
            self._render_current()
        elif event.key in ("escape", "q"):
            plt.close(self._viewer_fig)
