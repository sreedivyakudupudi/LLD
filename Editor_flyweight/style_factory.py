from style import Style
class StyleFactory:
    def __init__(self):
        self.styles = {}

    def get_style(self, font, size, color, format):
        key = (font, size, color, format)
        if key not in self.styles:
            print(f"Creating new style: Font={font}, Size={size}, Color={color}")
            self.styles[key] = Style(font, size, color, format)
        else:
            print(f"Reusing existing style: Font={font}, Size={size}, Color={color}")
        return self.styles[key]

    def get_total_styles(self):
        return len(self.styles)