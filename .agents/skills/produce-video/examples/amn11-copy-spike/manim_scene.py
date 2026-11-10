"""Layer 3, renderer (Manim CE): draws the STEPS of model.py, nothing else (AMN-11 CH-4).
Render (from this folder, in a venv with manim):  manim -qh --fps 30 -r 1080,1920 manim_scene.py CopySpike
"""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from manim import *
from model import NODES, STEPS, INSIGHT

config.frame_width, config.frame_height = 9, 16
FONT, MONO = 'Be Vietnam Pro', 'DejaVu Sans Mono'
BG = '#12161A'; GOLD = '#DEB45A'
COL = {'ok': WHITE, 'shared': YELLOW, 'closed': RED, 'error': RED, 'new': GREEN}

def fit(m, w):
    return m.scale_to_fit_width(w) if m.width > w else m

def box(n, status):
    c = COL.get(status, WHITE)
    r = RoundedRectangle(corner_radius=0.18, width=3.3, height=1.1, stroke_color=c, stroke_width=5,
                         fill_color=c, fill_opacity=0.12 if status != 'ok' else 0.05)
    t = Text(n.label, font=FONT if n.id != 'sock' else MONO, font_size=34, color=c)
    g = VGroup(r, t).move_to([n.pos[0], n.pos[1], 0])
    if status == 'closed' and n.id == 'conn':
        g.add(Cross(r, stroke_color=RED, stroke_width=6))
    return g

def arrow(a, b, color=GREY_B):
    pa, pb = np.array([*NODES[a].pos, 0]), np.array([*NODES[b].pos, 0])
    return Arrow(pa, pb, buff=0.7, stroke_width=6, color=color, max_tip_length_to_length_ratio=0.12)

class CopySpike(Scene):
    def construct(self):
        self.camera.background_color = BG
        line = DashedLine([-4.2, -3.25, 0], [4.2, -3.25, 0], color=GREY_C)
        lm = Text('Bộ nhớ chương trình', font=FONT, font_size=30, color=GREY_B).move_to([-2.2, -2.8, 0])
        lo = Text('Hệ điều hành, mạng', font=FONT, font_size=30, color=GREY_B).move_to([-2.3, -3.7, 0])
        self.add(line, lm, lo)
        nodes, edges = {}, {}
        cap = code = ban = None
        for st in STEPS:
            anims = []
            want = {i: box(NODES[i], st.status.get(i, 'ok')) for i in st.nodes}
            for i in list(nodes):
                if i not in want: anims.append(FadeOut(nodes.pop(i)))
            for i, g in want.items():
                if i in nodes and len(nodes[i]) == len(g): anims.append(Transform(nodes[i], g))
                elif i in nodes: anims.append(FadeTransform(nodes[i], g)); nodes[i] = g   # structure changed (e.g. the cross): no glyph morph
                else: nodes[i] = g; anims.append(FadeIn(g, shift=0.2 * DOWN))
            want_e = {e: arrow(*e, color=COL['shared'] if st.status.get(e[1]) == 'shared' else GREY_B) for e in st.edges}
            for e in list(edges):
                if e not in want_e: anims.append(FadeOut(edges.pop(e)))
            for e, a in want_e.items():
                if e in edges: anims.append(Transform(edges[e], a))
                else: edges[e] = a; anims.append(GrowArrow(a))
            new_code = Text(st.code, font=MONO, font_size=30, color=GOLD).move_to([0, 6.3, 0])
            new_cap = fit(Text(st.caption, font=FONT, font_size=44, weight=BOLD, line_spacing=1.1), 8.4).move_to([0, 4.9, 0])
            anims += [FadeTransform(code, new_code) if code else FadeIn(new_code),   # fade, never morph glyphs of text
                      FadeTransform(cap, new_cap) if cap else FadeIn(new_cap)]
            code, cap = new_code, new_cap
            if ban: anims.append(FadeOut(ban)); ban = None
            self.play(*anims, run_time=1.2)
            if st.banner:
                ban = fit(Text(st.banner, font=MONO, font_size=30, color=RED), 8.4).move_to([0, -6.4, 0])
                self.play(Write(ban), run_time=0.8)
            self.wait(max(0.5, st.seconds - 2.0))
        end = fit(Text(INSIGHT, font=FONT, font_size=44, weight=BOLD, color=GOLD, line_spacing=1.2), 8.2).move_to([0, 0, 0])
        self.play(*[FadeOut(m) for m in [*nodes.values(), *edges.values(), code, cap, line, lm, lo] + ([ban] if ban else [])], run_time=0.8)
        self.play(Write(end), run_time=1.5); self.wait(2.5)
