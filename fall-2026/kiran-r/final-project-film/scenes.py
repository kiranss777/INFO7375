"""scenes.py — Manim scenes for final-project-film.

Pitch: a conversational layer over siloed enterprise data, shipped as an MCP server.
One simple drawn picture per beat. Every picture is CONSTRUCTED (a sketch of
something that does not exist yet) and says so on screen.
Palette: Meridian — white paper, navy ink, one vivid-blue accent, coral at most once.
Georgia for headings, Arial for labels and numbers.
"""
import json
from pathlib import Path

from manim import *

PAPER = ManimColor("#FFFFFF")
INK = ManimColor("#051C2C")
TEXT = ManimColor("#231F20")
ACC = ManimColor("#2251FF")
FOCUS = ManimColor("#C0503A")   # darkened coral so text on white stays readable
MUTED = ManimColor("#656565")
RULE = ManimColor("#CCCCCC")
SURF = ManimColor("#F2F2F2")

# narration durations are the clock: each scene paces itself to its beat's audio
# (Gate A runs a copy of this file elsewhere, so a missing sheet means no padding)
_SHEET = next((p for p in (Path(__file__).with_name("beat_sheet.json"), Path("beat_sheet.json"))
               if p.exists()), None)
DUR = {b["beat_id"]: b.get("actual_duration_s", b["estimated_duration_s"])
       for b in json.loads(_SHEET.read_text(encoding="utf-8"))["beats"]} if _SHEET else {}


def head(s, size=40):
    return Text(s, font="Georgia", weight=BOLD, font_size=size, color=INK)


def lab(s, size=26, color=TEXT, bold=False):
    return Text(s, font="Arial", weight=BOLD if bold else NORMAL, font_size=size, color=color)


def card(w, h, fill=PAPER, stroke=INK, sw=2):
    return RoundedRectangle(corner_radius=0.12, width=w, height=h, stroke_color=stroke,
                            stroke_width=sw, fill_color=fill, fill_opacity=1)


def open_beat(scene, title):
    scene.camera.background_color = PAPER
    t = head(title).to_edge(UP, buff=0.75)
    tag = lab("constructed sketch  ·  not built yet", 20, MUTED).to_edge(DOWN, buff=0.62).align_to(RIGHT * 6.1, RIGHT)
    scene.play(FadeIn(t), FadeIn(tag), run_time=0.6)


def at(scene, bid, frac):
    """Wait until this fraction of the beat's narration has played."""
    scene.wait(max(0.05, DUR.get(bid, 0) * frac - scene.renderer.time))


def hold(scene, bid):
    scene.wait(max(0.5, DUR.get(bid, 0) - scene.renderer.time))


class B00_SilosToLayer(Scene):
    bid, title = "B00", "Enterprise data lives in silos"

    def construct(self):
        open_beat(self, self.title)
        names = ["database A\nschema A", "database B\nschema B", "policies\n.pdf", "governance\n.docx", "wiki\npages"]
        silos = VGroup()
        for i, n in enumerate(names):
            c = card(2.1, 1.6, fill=SURF, stroke=INK)
            c.move_to([-4.6 + i * 2.3, -1.7, 0])
            silos.add(VGroup(c, lab(n, 22, INK, bold=True).move_to(c)))
        self.play(LaggedStart(*[FadeIn(s, shift=UP * 0.2) for s in silos], lag_ratio=0.25), run_time=2.0)
        at(self, self.bid, 0.45)
        apart = lab("none of them talk to each other", 24, MUTED).move_to(UP * 0.05)
        self.play(FadeIn(apart), run_time=0.6)
        at(self, self.bid, 0.65)
        layer = card(11.4, 0.95, stroke=ACC, sw=4).move_to(UP * 0.4)
        ll = lab("one conversational layer (planned)", 26, ACC, bold=True).move_to(layer)
        links = VGroup(*[Line(layer.get_bottom() + RIGHT * s[0].get_center()[0], s[0].get_top(), color=ACC, stroke_width=3)
                         for s in silos])
        ask = card(6.4, 0.8, fill=SURF, stroke=RULE).move_to(UP * 1.85)
        askl = lab("ask in plain English  →  answer with sources", 24).move_to(ask)
        self.play(FadeOut(apart), FadeIn(layer), FadeIn(ll), run_time=0.8)
        self.play(Create(links), run_time=1.0)
        self.play(FadeIn(ask), FadeIn(askl), run_time=0.8)
        hold(self, self.bid)


class B01_McpPlugs(Scene):
    bid, title = "B01", "Shipped as an MCP server"

    def construct(self):
        open_beat(self, self.title)
        src = card(3.0, 2.0, fill=SURF).move_to(LEFT * 4.6 + DOWN * 0.3)
        srcl = lab("enterprise\nsilos", 26, INK, bold=True).move_to(src)
        srv = card(3.4, 2.0, stroke=ACC, sw=4).move_to(DOWN * 0.3)
        srvl = lab("MCP server\n(planned)", 28, ACC, bold=True).move_to(srv)
        self.play(FadeIn(src), FadeIn(srcl), run_time=0.6)
        self.play(GrowArrow(Arrow(src.get_right(), srv.get_left(), color=INK, buff=0.1)),
                  FadeIn(srv), FadeIn(srvl), run_time=0.8)
        at(self, self.bid, 0.3)
        for i, n in enumerate(["Claude", "Cursor", "your app"]):
            c = card(2.8, 1.0).move_to([4.6, 1.3 - i * 1.6, 0])
            self.play(GrowArrow(Arrow(srv.get_right(), c.get_left(), color=INK, buff=0.1)),
                      FadeIn(c), FadeIn(lab(n, 26, INK, bold=True).move_to(c)), run_time=0.6)
        at(self, self.bid, 0.75)
        note = lab("plug in and use downstream: no new dashboard", 24, MUTED).move_to(DOWN * 2.6 + LEFT * 2.2)
        self.play(FadeIn(note), run_time=0.6)
        hold(self, self.bid)


class B02_CrossSiloQuestion(Scene):
    bid, title = "B02", "One question, several silos"

    def construct(self):
        open_beat(self, self.title)
        q = card(7.4, 0.9, fill=SURF, stroke=RULE).move_to(UP * 2.0)
        ql = lab("a typical business question", 26).move_to(q)
        self.play(FadeIn(q), FadeIn(ql), run_time=0.6)
        specs = [("database A", "key: entity_id"), ("database B", "key: REF-00123"), ("policy.pdf", "the rule that applies")]
        for i, (n, sub) in enumerate(specs):
            c = card(3.6, 1.9).move_to([-4.3 + i * 4.3, -0.5, 0])
            g = VGroup(lab(n, 26, INK, bold=True), lab(sub, 22, MUTED)).arrange(DOWN, buff=0.2).move_to(c)
            at(self, self.bid, 0.2 + i * 0.13)
            self.play(GrowArrow(Arrow(q.get_bottom(), c.get_top(), color=INK, buff=0.1)), FadeIn(c), FadeIn(g), run_time=0.6)
        at(self, self.bid, 0.72)
        mis = lab("same entity, different keys: matched by hand", 24, FOCUS, bold=True).move_to(DOWN * 2.15 + LEFT * 2.1)
        self.play(FadeIn(mis), run_time=0.6)
        hold(self, self.bid)


class B03_Alternatives(Scene):
    bid, title = "B03", "What already exists"

    def construct(self):
        open_beat(self, self.title)
        cols = [("Snowflake\nCortex Agents", ["SQL + documents", "data must live\nin Snowflake"]),
                ("Vanna", ["open-source\ntext-to-SQL", "databases only"]),
                ("MCP database\nservers", ["one database\nat a time"]),
                ("this project\n(planned)", ["many silos,\ndifferent schemas", "one MCP server", "cited answers"])]
        for i, (name, rows) in enumerate(cols):
            mine = i == 3
            c = card(2.8, 4.9, stroke=ACC if mine else INK, sw=4 if mine else 2).move_to([-4.65 + i * 3.1, -0.45, 0])
            n = lab(name, 22, ACC if mine else INK, bold=True).move_to(c.get_top() + DOWN * 0.6)
            body = VGroup(*[lab(r, 19) for r in rows]).arrange(DOWN, buff=0.4).move_to(c.get_center() + DOWN * 0.45)
            at(self, self.bid, [0.0, 0.3, 0.5, 0.68][i])
            self.play(FadeIn(c), FadeIn(n), run_time=0.5)
            self.play(LaggedStart(*[FadeIn(b) for b in body], lag_ratio=0.3), run_time=0.9)
        foot = lab("looked at 2026-10-25", 20, MUTED).move_to(DOWN * 3.22 + LEFT * 4.6)
        self.play(FadeIn(foot), run_time=0.5)
        hold(self, self.bid)


class B04_CheckerGate(Scene):
    bid, title = "B04", "Nothing reaches you unchecked"

    def construct(self):
        open_beat(self, self.title)
        ans = card(2.6, 1.6, fill=SURF).move_to(LEFT * 5.0 + DOWN * 0.2)
        ansl = lab("draft\nanswer", 26, INK, bold=True).move_to(ans)
        gate = card(4.6, 4.6, stroke=ACC, sw=4).move_to(DOWN * 0.3)
        gl = lab("checker", 28, ACC, bold=True).move_to(gate.get_top() + DOWN * 0.45)
        c1 = lab("1. re-run the query:\n    same rows", 24).move_to(gate.get_center() + UP * 0.45)
        c2 = lab("2. every quote appears\n    word for word", 24).move_to(gate.get_center() + DOWN * 1.05)
        self.play(FadeIn(ans), FadeIn(ansl), FadeIn(gate), FadeIn(gl), run_time=0.8)
        self.play(GrowArrow(Arrow(ans.get_right(), gate.get_left(), color=INK, buff=0.1)), run_time=0.6)
        at(self, self.bid, 0.3)
        self.play(Write(c1), run_time=1.0)
        at(self, self.bid, 0.5)
        self.play(Write(c2), run_time=1.0)
        ok = card(2.4, 1.1, stroke=INK).move_to(RIGHT * 5.0 + UP * 1.0)
        bad = card(2.6, 1.1, stroke=FOCUS, sw=3).move_to(RIGHT * 5.0 + DOWN * 1.6)
        at(self, self.bid, 0.72)
        self.play(GrowArrow(Arrow(gate.get_right() + UP * 0.9, ok.get_left(), color=INK, buff=0.1)),
                  FadeIn(ok), FadeIn(lab("shown", 26, INK, bold=True).move_to(ok)), run_time=0.6)
        self.play(GrowArrow(Arrow(gate.get_right() + DOWN * 1.0, bad.get_left(), color=FOCUS, buff=0.1)),
                  FadeIn(bad), FadeIn(lab("“can't answer”", 24, FOCUS, bold=True).move_to(bad)), run_time=0.6)
        hold(self, self.bid)


class B05_RepoContents(Scene):
    bid, title = "B05", "What will exist: one public repository"

    def construct(self):
        open_beat(self, self.title)
        box = card(11.6, 5.2).move_to(DOWN * 0.45)
        root = lab("repository  (GitHub, planned)", 28, ACC, bold=True).move_to(box.get_top() + DOWN * 0.55).align_to(box, LEFT).shift(RIGHT * 0.45)
        items = [("server/", "the MCP server"),
                 ("data/db_a, db_b", "two databases, different schemas (synthetic)"),
                 ("data/policies/", "~20 documents: PDF, Word, Markdown"),
                 ("eval/answer_key", "~60 questions, answers written by hand"),
                 ("EVAL-LOG.md", "scores + failure analysis")]
        self.play(FadeIn(box), FadeIn(root), run_time=0.7)
        for i, (f, d) in enumerate(items):
            y = box.get_top()[1] - 1.3 - i * 0.8
            fl = lab(f, 25, INK, bold=True).move_to([0, y, 0]).align_to(box, LEFT).shift(RIGHT * 0.6)
            dl = lab(d, 22, MUTED).move_to([0, y, 0]).align_to(box, LEFT).shift(RIGHT * 4.3)
            at(self, self.bid, [0.12, 0.22, 0.42, 0.62, 0.8][i])
            self.play(FadeIn(VGroup(fl, dl), shift=RIGHT * 0.2), run_time=0.6)
        hold(self, self.bid)


class B06_FirstSixtySeconds(Scene):
    bid, title = "B06", "The reader's first sixty seconds"

    def construct(self):
        open_beat(self, self.title)
        who = lab("Target role: AI engineer  ·  Reader: hiring manager or engineer", 26, INK).move_to(UP * 2.3)
        self.play(FadeIn(who), run_time=0.6)
        line = Line(LEFT * 6, RIGHT * 6, color=INK, stroke_width=4).move_to(UP * 1.2)
        t0 = lab("0 s", 22, MUTED).next_to(line.get_left(), UP, buff=0.15)
        t1 = lab("60 s", 22, MUTED).next_to(line.get_right(), UP, buff=0.15)
        at(self, self.bid, 0.25)
        self.play(Create(line), FadeIn(t0), FadeIn(t1), run_time=0.8)
        stops = [("1 · recording", ["server inside Claude,", "answer + sources"]),
                 ("2 · scoreboard", ["right · wrong · refused", "wrong-but-confident"]),
                 ("3 · one command", ["runs on the", "bundled data"])]
        for i, (name, extra) in enumerate(stops):
            x = -4 + i * 4
            dot = Circle(radius=0.22, color=ACC, fill_color=ACC, fill_opacity=1).move_to([x, 1.2, 0])
            c = card(3.6, 2.6).move_to([x, -1.2, 0])
            cl = lab(name, 26, INK, bold=True).move_to(c.get_top() + DOWN * 0.6)
            ex = VGroup(*[lab(e, 20, ACC) for e in extra]).arrange(DOWN, buff=0.18).move_to(c.get_center() + DOWN * 0.45)
            at(self, self.bid, [0.4, 0.68, 0.82][i])
            self.play(FadeIn(dot), FadeIn(c), FadeIn(cl), FadeIn(ex), run_time=0.7)
        hold(self, self.bid)


class B07_SkillsMap(Scene):
    bid, title = "B07", "What it will prove"

    def construct(self):
        open_beat(self, self.title)
        core = card(3.4, 1.3, stroke=ACC, sw=4).move_to(DOWN * 0.2)
        self.play(FadeIn(core), FadeIn(lab("MCP server", 28, ACC, bold=True).move_to(core)), run_time=0.6)
        skills = [("prompt contracts", "the answer format", [-4.3, 1.5]),
                  ("verification", "the checker", [4.3, 1.5]),
                  ("agent loop", "route across silos + retry", [-4.4, -0.2]),
                  ("evaluation", "the answer key", [4.6, -0.2]),
                  ("source grounding", "every answer cited", [0, -2.05])]
        for i, (name, sub, (x, y)) in enumerate(skills):
            g = VGroup(lab(name, 26, INK, bold=True), lab(sub, 20, MUTED)).arrange(DOWN, buff=0.12).move_to([x, y, 0])
            ln = Line(core.get_center(), g.get_center(), buff=0.9, color=RULE, stroke_width=3).set_z_index(-1)
            at(self, self.bid, 0.1 + i * 0.13)
            self.play(Create(ln), FadeIn(g), run_time=0.6)
        at(self, self.bid, 0.78)
        warn = lab("won't prove: real enterprise data, real access control", 22, FOCUS, bold=True).move_to(DOWN * 2.98 + LEFT * 1.9)
        self.play(FadeIn(warn), run_time=0.6)
        hold(self, self.bid)


class B08_InOutFirst(Scene):
    bid, title = "B08", "In, out, and what runs first"

    def construct(self):
        open_beat(self, self.title)
        spec = [("IN", ["read-only questions", "two databases", "one folder of documents"], INK),
                ("OUT", ["no real company systems", "no writes", "no permission enforcement"], INK),
                ("FIRST", ["MCP server, one database", "connected to Claude", "20 table questions",
                           "proof: eval prints a score,", "log gets a dated row"], ACC)]
        for i, (name, rows, col) in enumerate(spec):
            c = card(4.0, 4.9, stroke=col, sw=4 if col == ACC else 2).move_to([-4.4 + i * 4.4, -0.45, 0])
            n = lab(name, 32, col, bold=True).move_to(c.get_top() + DOWN * 0.55)
            body = VGroup(*[lab(r, 20) for r in rows]).arrange(DOWN, buff=0.32).move_to(c.get_center() + DOWN * 0.3)
            at(self, self.bid, [0.02, 0.2, 0.52][i])
            self.play(FadeIn(c), FadeIn(n), run_time=0.5)
            self.play(LaggedStart(*[FadeIn(b) for b in body], lag_ratio=0.3), run_time=1.0)
        hold(self, self.bid)


class B09_RiskJoin(Scene):
    bid, title = "B09", "The risk: a quiet wrong join"

    def construct(self):
        open_beat(self, self.title)
        a = card(4.0, 1.2, fill=SURF).move_to(LEFT * 4.1 + UP * 0.9)
        b = card(4.0, 1.2, fill=SURF).move_to(LEFT * 4.1 + DOWN * 1.5)
        al = lab("database A:  id = 123", 22, INK, bold=True).move_to(a)
        bl = lab("database B:  ref = REF-00123", 20, INK, bold=True).move_to(b)
        self.play(FadeIn(a), FadeIn(al), FadeIn(b), FadeIn(bl), run_time=0.8)
        at(self, self.bid, 0.18)
        bad = lab("runs fine, matches the wrong records", 22, FOCUS, bold=True).move_to(LEFT * 3.4 + DOWN * 0.3)
        self.play(FadeIn(bad), run_time=0.6)
        fixes = ["hand-written key mapping, with tests",
                 "questions built to trip it",
                 "“wrong but confident” counted on its own",
                 "expected answers written first"]
        rows = VGroup(*[lab("→  " + f, 22) for f in fixes]).arrange(DOWN, buff=0.5, aligned_edge=LEFT).move_to(RIGHT * 2.75 + DOWN * 0.3)
        for r, f in zip(rows, [0.42, 0.58, 0.68, 0.85]):
            at(self, self.bid, f)
            self.play(FadeIn(r, shift=RIGHT * 0.2), run_time=0.5)
        hold(self, self.bid)


class B10_HaveVsNew(Scene):
    bid, title = "B10", "Why this project: mostly learning"

    def construct(self):
        open_beat(self, self.title)
        have = card(5.6, 4.8).move_to(LEFT * 3.2 + DOWN * 0.45)
        hl = lab("ALREADY HAVE", 28, INK, bold=True).move_to(have.get_top() + DOWN * 0.5)
        h1 = lab("checking AI output\nagainst a source", 26).move_to(have.get_center() + UP * 0.5)
        ev = card(4.8, 1.5, fill=SURF, stroke=RULE).move_to(have.get_center() + DOWN * 1.25)
        evl = lab("ASGN3 (Oct 2026), real:\nadded skills found in\n12 of 13 tailored résumés", 20, INK).move_to(ev)
        new = card(5.6, 4.8, stroke=ACC, sw=4).move_to(RIGHT * 3.2 + DOWN * 0.45)
        nl = lab("NEW TO ME", 28, ACC, bold=True).move_to(new.get_top() + DOWN * 0.5)
        nb = VGroup(lab("building MCP servers", 26), lab("text-to-SQL\nacross schemas", 26),
                    lab("document retrieval", 26)).arrange(DOWN, buff=0.45).move_to(new.get_center() + DOWN * 0.2)
        self.play(FadeIn(have), FadeIn(hl), run_time=0.6)
        at(self, self.bid, 0.2)
        self.play(FadeIn(h1), run_time=0.6)
        at(self, self.bid, 0.35)
        self.play(FadeIn(ev), FadeIn(evl), run_time=0.7)
        at(self, self.bid, 0.7)
        self.play(FadeIn(new), FadeIn(nl), run_time=0.6)
        self.play(LaggedStart(*[FadeIn(x) for x in nb], lag_ratio=0.5), run_time=1.6)
        hold(self, self.bid)


class B11_ExistsVsWill(Scene):
    bid, title = "B11", "Where it stands today"

    def construct(self):
        open_beat(self, self.title)
        ex = card(5.0, 4.8, stroke=INK).move_to(LEFT * 3.2 + DOWN * 0.45)
        exl = lab("EXISTS TODAY", 28, INK, bold=True).move_to(ex.get_top() + DOWN * 0.5)
        exb = VGroup(lab("project brief", 26), lab("this film", 26)).arrange(DOWN, buff=0.45).move_to(ex.get_center() + DOWN * 0.1)
        wl = card(5.6, 4.8, stroke=ACC, sw=4).move_to(RIGHT * 3.0 + DOWN * 0.45)
        wll = lab("WILL EXIST", 28, ACC, bold=True).move_to(wl.get_top() + DOWN * 0.5)
        wb = VGroup(*[lab(s, 23) for s in ["MCP server + checker", "synthetic company data",
                                             "answer key + eval", "EVAL-LOG + failure analysis"]]).arrange(DOWN, buff=0.4).move_to(wl.get_center() + DOWN * 0.2)
        self.play(FadeIn(ex), FadeIn(exl), FadeIn(exb), run_time=0.8)
        self.play(FadeIn(wl), FadeIn(wll), LaggedStart(*[FadeIn(x) for x in wb], lag_ratio=0.3), run_time=1.4)
        hold(self, self.bid)
