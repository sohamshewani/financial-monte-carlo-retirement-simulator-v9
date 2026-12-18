class Asset:
    def __init__(self, name: str, value: float):
        self.name = name
        self.value = value
        self.growth_rate = 0.05  # Default growth rate

    def update_growth_rate(self, growth_rate: float) -> None:
        self.growth_rate = growth_rate

    def simulate_growth(self, years: int) -> float:
        return self.value * (1 + self.growth_rate) ** years