from colorthief import ColorThief
import matplotlib.pyplot as plt

def palette_colours_show(image):
    # Load image and extract dominant colors
    ct = ColorThief(image)
    palette = ct.get_palette(color_count=5)  # get top 5 colors

    # Normalize RGB values for matplotlib (0-1)
    colors_norm = [(r/255, g/255, b/255) for r, g, b in palette]
    # Convert RGB to hex codes
    hex_codes = [f"#{r:02x}{g:02x}{b:02x}" for r, g, b in palette]

    # Create a horizontal bar showing the color palette
    fig, ax = plt.subplots(figsize=(5, 1))
    ax.imshow([colors_norm])  # display colors as a row
    ax.set_xticks(range(len(palette)))  # set tick for each color
    ax.set_xticklabels(hex_codes, fontsize=10)  # show hex code
    ax.set_yticks([])  # remove y-axis ticks

    plt.subplots_adjust(left=0, right=1, top=1, bottom=0)  # remove margins

    # Save palette image
    plt.savefig("static/colours.png")
    plt.close(fig)

    # Return list of hex codes
    return hex_codes
