from manimlib import *


class BlockchainIntro(Scene):
    """Episode 01: a visual introduction to blockchain fundamentals."""

    def construct(self):
        title = Text("HOW BLOCKCHAIN WORKS", font_size=48)
        subtitle = Text("A visual introduction", font_size=26, color=GREY_B)
        subtitle.next_to(title, DOWN, buff=0.25)
        self.play(FadeIn(title, shift=UP), FadeIn(subtitle, shift=UP))
        self.wait(1)
        self.play(FadeOut(title), FadeOut(subtitle))

        self.show_transactions()
        self.show_block_structure()
        self.show_hash_linking()
        self.show_tamper_detection()
        self.show_consensus()
        self.show_summary()

    def heading(self, text):
        label = Text(text, font_size=38)
        label.to_edge(UP)
        self.play(FadeIn(label, shift=DOWN))
        return label

    def show_transactions(self):
        heading = self.heading("1. Transactions")
        rows = VGroup(
            Text("Alice  →  Bob      2.0 COIN", font_size=30),
            Text("Carol  →  Dave     0.5 COIN", font_size=30),
            Text("Eve    →  Frank    1.2 COIN", font_size=30),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.35)
        rows.move_to(ORIGIN)
        self.play(LaggedStart(*[FadeIn(row, shift=RIGHT) for row in rows], lag_ratio=0.3))
        self.wait(1)
        self.play(FadeOut(rows), FadeOut(heading))

    def show_block_structure(self):
        heading = self.heading("2. Transactions are grouped into blocks")
        block = RoundedRectangle(width=5.8, height=3.3, corner_radius=0.2)
        block.set_stroke(BLUE_B, 3)
        name = Text("BLOCK #1", font_size=34, color=BLUE_B)
        txs = VGroup(
            Text("Transaction A", font_size=24),
            Text("Transaction B", font_size=24),
            Text("Transaction C", font_size=24),
        ).arrange(DOWN, buff=0.18)
        content = VGroup(name, txs).arrange(DOWN, buff=0.3).move_to(block)
        self.play(ShowCreation(block), FadeIn(content))
        self.wait(1)
        self.play(FadeOut(block), FadeOut(content), FadeOut(heading))

    def show_hash_linking(self):
        heading = self.heading("3. Hashes connect the blocks")
        blocks = VGroup()
        for i, color in enumerate([BLUE_B, TEAL_B, GREEN_B]):
            rect = RoundedRectangle(width=3.0, height=2.2, corner_radius=0.15)
            rect.set_stroke(color, 3)
            label = Text(f"BLOCK {i + 1}", font_size=25, color=color)
            hash_text = Text(f"Hash: {['A91F', 'B72C', 'C408'][i]}", font_size=19)
            group = VGroup(rect, label, hash_text)
            label.move_to(rect.get_center() + UP * 0.35)
            hash_text.move_to(rect.get_center() + DOWN * 0.35)
            blocks.add(group)
        blocks.arrange(RIGHT, buff=0.65).shift(DOWN * 0.25)
        arrows = VGroup()
        for left, right in zip(blocks[:-1], blocks[1:]):
            arrow = Arrow(left.get_right(), right.get_left(), buff=0.08, stroke_width=3)
            arrows.add(arrow)
        self.play(LaggedStart(*[FadeIn(b) for b in blocks], lag_ratio=0.25))
        self.play(LaggedStart(*[GrowArrow(a) for a in arrows], lag_ratio=0.25))
        note = Text("Each block stores the previous block's hash.", font_size=24, color=GREY_B)
        note.to_edge(DOWN)
        self.play(FadeIn(note))
        self.wait(1.5)
        self.play(FadeOut(blocks), FadeOut(arrows), FadeOut(note), FadeOut(heading))

    def show_tamper_detection(self):
        heading = self.heading("4. Changing data breaks the chain")
        block = RoundedRectangle(width=3.0, height=2.0, corner_radius=0.15)
        block.set_stroke(BLUE_B, 3)
        label = Text("BLOCK 1", font_size=27).move_to(block.get_center() + UP * 0.3)
        digest = Text("Hash: A91F", font_size=21, color=GREEN_B)
        digest.move_to(block.get_center() + DOWN * 0.35)
        group = VGroup(block, label, digest).shift(LEFT * 3)
        changed = Text("Transaction altered!", font_size=25, color=RED)
        changed.next_to(group, DOWN, buff=0.35)
        next_block = RoundedRectangle(width=3.0, height=2.0, corner_radius=0.15)
        next_block.set_stroke(RED, 3).shift(RIGHT * 3)
        next_label = Text("BLOCK 2", font_size=27).move_to(next_block.get_center() + UP * 0.3)
        prev = Text("Previous: A91F", font_size=19).move_to(next_block.get_center() + DOWN * 0.35)
        next_group = VGroup(next_block, next_label, prev)
        arrow = Arrow(group.get_right(), next_group.get_left(), buff=0.12)
        warning = Text("HASH MISMATCH", font_size=30, color=RED).to_edge(DOWN)
        self.play(FadeIn(group), FadeIn(next_group), GrowArrow(arrow))
        self.play(FadeIn(changed))
        self.play(Transform(digest, Text("Hash: F33B", font_size=21, color=RED).move_to(digest)))
        self.play(Indicate(prev, color=RED), FadeIn(warning))
        self.wait(1.5)
        self.play(FadeOut(group), FadeOut(next_group), FadeOut(arrow),
                  FadeOut(changed), FadeOut(warning), FadeOut(heading))

    def show_consensus(self):
        heading = self.heading("5. The network agrees on valid blocks")
        nodes = VGroup()
        for label in ["NODE A", "NODE B", "NODE C", "NODE D"]:
            dot = Circle(radius=0.48, color=TEAL_B, stroke_width=3)
            text = Text(label, font_size=18).next_to(dot, DOWN, buff=0.12)
            nodes.add(VGroup(dot, text))
        nodes.arrange(RIGHT, buff=0.8).move_to(ORIGIN)
        self.play(LaggedStart(*[FadeIn(node, scale=0.8) for node in nodes], lag_ratio=0.2))
        links = VGroup()
        for left, right in zip(nodes[:-1], nodes[1:]):
            links.add(Line(left[0].get_right(), right[0].get_left(), color=GREY_B))
        self.play(*[ShowCreation(link) for link in links])
        caption = Text("Participants follow shared validation rules.", font_size=25, color=GREY_B)
        caption.to_edge(DOWN)
        self.play(FadeIn(caption))
        self.wait(1.5)
        self.play(FadeOut(nodes), FadeOut(links), FadeOut(caption), FadeOut(heading))

    def show_summary(self):
        title = Text("BLOCKCHAIN", font_size=48, color=BLUE_B)
        points = VGroup(
            Text("Transactions are grouped into blocks.", font_size=27),
            Text("Cryptographic hashes link the history.", font_size=27),
            Text("Network rules help participants agree.", font_size=27),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.35)
        title.to_edge(UP)
        points.move_to(ORIGIN)
        footer = Text("BLOCKCHAIN LEARN  •  EPISODE 01", font_size=20, color=GREY_B)
        footer.to_edge(DOWN)
        self.play(FadeIn(title), LaggedStart(*[FadeIn(p, shift=UP) for p in points], lag_ratio=0.25))
        self.play(FadeIn(footer))
        self.wait(3)
