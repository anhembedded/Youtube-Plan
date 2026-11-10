"""Prototype 1 (code transformation), reusing the style of manim_scene.py: the same five lines of Python,
shallow then deep copy, with the output each one really prints (facts.py, 2026-11-10)."""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from manim import *
from manim_scene import FONT, MONO, BG, GOLD, fit

config.frame_width, config.frame_height = 9, 16
LINES = ['import copy, socket', 'class Client:', '    def __init__(self):', '        self.sock = socket.socket()', '', 'a = Client()']

class CodeSpike(Scene):
    def construct(self):
        self.camera.background_color = BG
        title = fit(Text('Bạn nghĩ deep copy\nchép luôn mọi thứ?', font=FONT, font_size=50, weight=BOLD, line_spacing=1.1), 8.4).move_to([0, 5.6, 0])
        code = Code(code_string='\n'.join(LINES), language='python', formatter_style='monokai', add_line_numbers=False,
                    paragraph_config={'font': MONO, 'font_size': 28}, background='rectangle').move_to([0, 1.6, 0])
        code = fit(code, 8.4)
        panel = VGroup()
        self.play(FadeIn(title), FadeIn(code), run_time=1.0); self.wait(1.0)
        l1 = Text('b = copy.copy(a)', font=MONO, font_size=30, color=GOLD).next_to(code, DOWN, buff=0.6)
        o1 = Text('b.sock is a.sock  →  True', font=MONO, font_size=30, color=YELLOW).next_to(l1, DOWN, buff=0.4)
        self.play(Write(l1), run_time=0.8); self.play(FadeIn(o1, shift=0.2 * UP)); self.wait(1.5)
        l2 = Text('b = copy.deepcopy(a)', font=MONO, font_size=30, color=GOLD).move_to(l1)
        o2 = fit(Text("TypeError: cannot pickle 'socket' object", font=MONO, font_size=30, color=RED), 8.4).move_to(o1)
        self.play(FadeTransform(l1, l2), FadeOut(o1), run_time=1.0); self.play(FadeIn(o2, shift=0.2 * UP)); self.wait(1.2)
        note = fit(Text('Socket là tài nguyên của hệ điều hành,\nkhông phải dữ liệu trong bộ nhớ', font=FONT, font_size=36, line_spacing=1.1), 8.4).next_to(o2, DOWN, buff=0.7)
        self.play(FadeIn(note)); self.wait(2.0)
