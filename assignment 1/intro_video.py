from manim import *

# ===============================
# CONFIGURATION
# ===============================
class Colors:
    PRIMARY = "#1E90FF"  # deduced from Imran's Lab website
    SECONDARY = "#FF6347"
    BACKGROUND = "#F0F0F0"

# ===============================
# OPENING BRANDING
# ===============================
class OpeningBranding(Scene):
    def construct(self):
        # Logo Text
        logo = Text("Imran's Lab", font_size=72, color=Colors.PRIMARY)
        slogan = Text("Learn. Build. Innovate.", font_size=36, color=Colors.SECONDARY)
        slogan.next_to(logo, DOWN)

        # Animation
        self.play(FadeIn(logo, shift=UP))
        self.play(FadeIn(slogan, shift=DOWN))
        self.wait(5)
        self.play(FadeOut(logo), FadeOut(slogan))

# ===============================
# MAIN INTRODUCTION
# ===============================
class MainIntroduction(Scene):
    def construct(self):
        # Your Name
        name = Text("Hello! I'm Ahnaf Tahmid", font_size=48, color=Colors.PRIMARY)
        name.to_edge(UP)
        
        # Fun Fact
        fun_fact = Text("Fun Fact: I love learning Python!", font_size=36, color=Colors.SECONDARY)
        fun_fact.next_to(name, DOWN, buff=1)
        
        # Excitement About Internship
        excitement = Text("Excited to contribute at Imran's Lab!", font_size=36, color=Colors.PRIMARY)
        excitement.next_to(fun_fact, DOWN, buff=0.5)
        
        # Animations
        self.play(FadeIn(name))
        self.wait(1)
        self.play(FadeIn(fun_fact))
        self.wait(1)
        self.play(FadeIn(excitement))
        self.wait(5)
        self.play(*[FadeOut(mob) for mob in self.mobjects])

# ===============================
# CLOSING BRANDING
# ===============================
class ClosingBranding(Scene):
    def construct(self):
        # Reuse opening branding
        logo = Text("Imran's Lab", font_size=72, color=Colors.PRIMARY)
        slogan = Text("Learn. Build. Innovate.", font_size=36, color=Colors.SECONDARY)
        slogan.next_to(logo, DOWN)

        # Animation
        self.play(FadeIn(logo, shift=UP))
        self.play(FadeIn(slogan, shift=DOWN))
        self.wait(5)
        self.play(FadeOut(logo), FadeOut(slogan))
