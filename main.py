from pathlib import Path

TEXT = (
    "7:10 a.m., one glass, no café queue: the 4-60-180 iced matcha latte.\n"
    "4g ceremonial matcha · 60g water · 180g cold whole milk · 12g honey · 100g ice\n"
    "1. Sift matcha into a bowl, add water at 75°C, whisk in a fast W for 20 seconds till foamy; whisk in the honey.\n"
    "2. Ice into a 400ml glass, milk over it.\n"
    "3. Pour the matcha slowly over an ice cube — it floats as a green layer.\n"
    "Tip: past 80°C ceremonial matcha turns bitter; 75°C keeps it sweet. Stir once: first sip green, last sip milk."
)


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
