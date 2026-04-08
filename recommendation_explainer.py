from manim import *


config.background_color = "#08111F"
config.frame_height = 8
config.frame_width = config.frame_height * 16 / 9


TEXT_PRIMARY = "#ECF3FF"
TEXT_SECONDARY = "#9FB1C9"
PANEL_FILL = "#101A2B"
PANEL_STROKE = "#223554"
GRID_COLOR = "#1B2940"
CYAN = "#5AD1FF"
BLUE = "#4F7CFF"
GREEN = "#54E3A8"
YELLOW = "#FFD166"
ORANGE = "#FF9F43"
RED = "#FF6B6B"
PINK = "#FF78B2"
PURPLE = "#B699FF"


TAG_COLORS = [CYAN, GREEN, YELLOW, PINK, BLUE]


def build_header(title: str, kicker: str) -> VGroup:
    kicker_text = Text(kicker, font_size=18, color=TEXT_SECONDARY)
    title_text = Text(title, font_size=34, color=TEXT_PRIMARY, weight=BOLD)
    line = Line(ORIGIN, RIGHT * 3.3, color=CYAN, stroke_width=2.4)
    group = VGroup(kicker_text, title_text, line).arrange(
        DOWN, aligned_edge=LEFT, buff=0.08
    )
    group.to_corner(UL, buff=0.45)
    return group


def glass_panel(width: float, height: float, stroke_color: str = PANEL_STROKE) -> RoundedRectangle:
    return RoundedRectangle(
        corner_radius=0.18,
        width=width,
        height=height,
        stroke_color=stroke_color,
        stroke_width=2,
        fill_color=PANEL_FILL,
        fill_opacity=0.82,
    )


def make_chip(
    text: str,
    color: str,
    font_size: int = 22,
    min_width: float = 1.1,
    height: float = 0.52,
) -> VGroup:
    label = Text(text, font_size=font_size, color=TEXT_PRIMARY)
    width = max(min_width, label.width + 0.55)
    body = RoundedRectangle(
        corner_radius=0.16,
        width=width,
        height=height,
        stroke_color=color,
        stroke_width=1.6,
        fill_color=color,
        fill_opacity=0.16,
    )
    dot = Circle(
        radius=0.045,
        stroke_width=0,
        fill_color=color,
        fill_opacity=1,
    )
    dot.move_to(body.get_left() + RIGHT * 0.18)
    label.move_to(body.get_center() + RIGHT * 0.09)
    return VGroup(body, dot, label)


def make_badge(symbol: str, label: str, color: str) -> VGroup:
    outer = Circle(
        radius=0.40,
        stroke_color=color,
        stroke_width=2.2,
        fill_color=color,
        fill_opacity=0.10,
    )
    inner = Circle(
        radius=0.24,
        stroke_color=color,
        stroke_width=1.4,
        fill_color=color,
        fill_opacity=0.06,
    )
    center_text = Text(symbol, font_size=24, color=TEXT_PRIMARY, weight=BOLD)
    title = Text(label, font_size=20, color=TEXT_SECONDARY)
    icon = VGroup(outer, inner, center_text)
    title.next_to(icon, DOWN, buff=0.16)
    return VGroup(icon, title)


def make_assistant_core() -> VGroup:
    panel = glass_panel(2.9, 3.0, stroke_color=CYAN)
    halo = Circle(
        radius=0.72,
        stroke_color=CYAN,
        stroke_width=1.8,
        fill_color=CYAN,
        fill_opacity=0.06,
    )
    ring = Circle(radius=0.50, stroke_color=BLUE, stroke_width=2)
    nucleus = RegularPolygon(
        n=6,
        radius=0.24,
        color=GREEN,
        fill_color=GREEN,
        fill_opacity=0.90,
        stroke_width=0,
    )
    beam_h = Line(LEFT * 0.28, RIGHT * 0.28, color=TEXT_PRIMARY, stroke_width=2.2)
    beam_v = Line(UP * 0.28, DOWN * 0.28, color=TEXT_PRIMARY, stroke_width=2.2)
    core = VGroup(halo, ring, nucleus, beam_h, beam_v)
    core.move_to(panel.get_center() + UP * 0.28)
    title = Text("推荐助手", font_size=26, color=TEXT_PRIMARY, weight=BOLD)
    subtitle = Text("行为聚合", font_size=18, color=TEXT_SECONDARY)
    labels = VGroup(title, subtitle).arrange(DOWN, buff=0.08)
    labels.move_to(panel.get_bottom() + UP * 0.54)
    return VGroup(panel, core, labels)


def make_card(
    title: str,
    color: str,
    width: float = 1.35,
    height: float = 0.78,
    subtitle: str | None = None,
    title_size: int = 18,
) -> VGroup:
    body = RoundedRectangle(
        corner_radius=0.12,
        width=width,
        height=height,
        stroke_color=color,
        stroke_width=1.8,
        fill_color=color,
        fill_opacity=0.14,
    )
    stripe = Rectangle(
        width=0.08,
        height=height * 0.72,
        stroke_width=0,
        fill_color=color,
        fill_opacity=1,
    )
    stripe.move_to(body.get_left() + RIGHT * 0.18)
    title_text = Text(title, font_size=title_size, color=TEXT_PRIMARY, weight=BOLD)
    if subtitle is None:
        title_text.move_to(body.get_center() + RIGHT * 0.08)
        return VGroup(body, stripe, title_text)

    subtitle_text = Text(subtitle, font_size=14, color=TEXT_SECONDARY)
    texts = VGroup(title_text, subtitle_text).arrange(DOWN, aligned_edge=LEFT, buff=0.04)
    texts.move_to(body.get_center() + RIGHT * 0.08)
    return VGroup(body, stripe, texts)


def make_stage_box(title: str, color: str, width: float = 2.2, height: float = 1.08) -> VGroup:
    box = RoundedRectangle(
        corner_radius=0.18,
        width=width,
        height=height,
        stroke_color=color,
        stroke_width=2.2,
        fill_color=color,
        fill_opacity=0.12,
    )
    glow = RoundedRectangle(
        corner_radius=0.18,
        width=width + 0.18,
        height=height + 0.18,
        stroke_color=color,
        stroke_width=1,
        fill_opacity=0,
        stroke_opacity=0.25,
    )
    label = Text(title, font_size=26, color=TEXT_PRIMARY, weight=BOLD)
    label.move_to(box)
    return VGroup(glow, box, label)


def make_formula_panel(formula: str, caption: str) -> VGroup:
    panel = glass_panel(4.6, 1.75, stroke_color=PURPLE)
    tex = MathTex(formula, font_size=38, color=TEXT_PRIMARY)
    tex.move_to(panel.get_center() + UP * 0.18)
    desc = Text(caption, font_size=18, color=TEXT_SECONDARY)
    desc.move_to(panel.get_bottom() + UP * 0.28)
    return VGroup(panel, tex, desc)


def make_horizontal_bars(
    labels: list[str],
    values: list[float],
    title: str,
    width: float = 3.9,
    height: float = 3.2,
) -> tuple[VGroup, VGroup]:
    panel = glass_panel(width, height, stroke_color=CYAN)
    title_text = Text(title, font_size=24, color=TEXT_PRIMARY, weight=BOLD)
    title_text.move_to(panel.get_top() + DOWN * 0.34)

    rows = VGroup()
    track_width = width - 1.95
    for index, (label, value) in enumerate(zip(labels, values)):
        label_text = Text(label, font_size=18, color=TEXT_SECONDARY)
        label_text.set_width(min(label_text.width, 0.9))
        label_text.scale_to_fit_height(0.24)
        track = RoundedRectangle(
            corner_radius=0.06,
            width=track_width,
            height=0.18,
            stroke_width=0,
            fill_color=GRID_COLOR,
            fill_opacity=1,
        )
        fill = RoundedRectangle(
            corner_radius=0.06,
            width=max(0.18, track_width * value),
            height=0.18,
            stroke_width=0,
            fill_color=TAG_COLORS[index % len(TAG_COLORS)],
            fill_opacity=1,
        )
        fill.align_to(track, LEFT)
        number = DecimalNumber(
            value,
            num_decimal_places=2,
            font_size=18,
            color=TEXT_PRIMARY,
        )
        bar_group = VGroup(track, fill)
        row = VGroup(label_text, bar_group, number).arrange(RIGHT, buff=0.2)
        rows.add(row)

    rows.arrange(DOWN, buff=0.34, aligned_edge=LEFT)
    rows.move_to(panel.get_center() + DOWN * 0.22 + RIGHT * 0.04)
    return VGroup(panel, title_text, rows), rows


def make_priority_row(title: str, score: float, color: str, width: float = 2.85) -> VGroup:
    body = RoundedRectangle(
        corner_radius=0.14,
        width=width,
        height=0.68,
        stroke_color=color,
        stroke_width=1.8,
        fill_color=color,
        fill_opacity=0.10,
    )
    label = Text(title, font_size=18, color=TEXT_PRIMARY)
    label.align_to(body, LEFT).shift(RIGHT * 0.25)
    value = DecimalNumber(score, num_decimal_places=2, font_size=18, color=color)
    value.align_to(body, RIGHT).shift(LEFT * 0.20)
    return VGroup(body, label, value)


def make_list_card(title: str, color: str, width: float = 2.7, height: float = 0.62) -> VGroup:
    body = RoundedRectangle(
        corner_radius=0.12,
        width=width,
        height=height,
        stroke_color=color,
        stroke_width=1.8,
        fill_color=color,
        fill_opacity=0.14,
    )
    label = Text(title, font_size=18, color=TEXT_PRIMARY)
    label.move_to(body.get_center())
    return VGroup(body, label)


def make_process_flow(labels: list[str]) -> VGroup:
    chips = VGroup(
        *[make_chip(text, CYAN if i == 0 else BLUE, font_size=20, min_width=1.8) for i, text in enumerate(labels)]
    )
    chips.arrange(RIGHT, buff=0.55)
    arrows = VGroup()
    for left_chip, right_chip in zip(chips[:-1], chips[1:]):
        arrows.add(
            Arrow(
                left_chip.get_right() + RIGHT * 0.06,
                right_chip.get_left() + LEFT * 0.06,
                buff=0.0,
                stroke_width=2.0,
                max_tip_length_to_length_ratio=0.16,
                color=TEXT_SECONDARY,
            )
        )
    return VGroup(chips, arrows)


class UserProfileEmbeddingScene(Scene):
    def construct(self):
        header = build_header("用户画像 / Embedding", "USER PROFILE")

        behaviors = VGroup(
            make_badge("点", "点击", CYAN),
            make_badge("停", "停留", GREEN),
            make_badge("赞", "点赞", YELLOW),
            make_badge("藏", "收藏", PINK),
            make_badge("跳", "跳过", RED),
        )
        behaviors.arrange(RIGHT, buff=0.35)
        behaviors.scale(0.92)
        behaviors.move_to(LEFT * 4.4 + DOWN * 0.5)
        behavior_title = Text("离散行为", font_size=24, color=TEXT_SECONDARY)
        behavior_title.next_to(behaviors, DOWN, buff=0.20)

        assistant = make_assistant_core().move_to(LEFT * 0.9 + UP * 0.1)

        tag_items = VGroup(
            make_chip("比赛", CYAN, min_width=1.45),
            make_chip("体育", GREEN, min_width=1.45),
            make_chip("学习", YELLOW, min_width=1.45),
            make_chip("娱乐", PINK, min_width=1.45),
            make_chip("宠物", BLUE, min_width=1.45),
        )
        tag_row_1 = VGroup(tag_items[0], tag_items[1], tag_items[2]).arrange(RIGHT, buff=0.24)
        tag_row_2 = VGroup(tag_items[3], tag_items[4]).arrange(RIGHT, buff=0.24)
        tags = VGroup(tag_row_1, tag_row_2).arrange(DOWN, buff=0.24, aligned_edge=LEFT)
        tags.move_to(RIGHT * 1.95 + UP * 0.15)
        feature_title = Text("抽象特征", font_size=24, color=TEXT_SECONDARY)
        feature_title.next_to(tags, DOWN, buff=0.20)

        embedding_panel, rows = make_horizontal_bars(
            ["比赛", "体育", "学习", "娱乐", "宠物"],
            [0.92, 0.74, 0.63, 0.48, 0.71],
            "用户画像 / Embedding",
            width=4.15,
            height=3.45,
        )
        embedding_panel.move_to(RIGHT * 4.9 + DOWN * 0.12)
        vector_title = Text("向量表示", font_size=24, color=TEXT_SECONDARY)
        vector_title.next_to(embedding_panel, DOWN, buff=0.16)

        arrow_to_assistant = VGroup(
            *[
                Arrow(
                    badge.get_right() + RIGHT * 0.05,
                    assistant[0].get_left() + LEFT * 0.02 + UP * (0.35 - 0.18 * i),
                    buff=0.0,
                    stroke_width=2.0,
                    max_tip_length_to_length_ratio=0.15,
                    color=BLUE,
                )
                for i, badge in enumerate(behaviors)
            ]
        )
        assistant_to_tags = Arrow(
            assistant[0].get_right() + RIGHT * 0.08,
            tags.get_left() + LEFT * 0.08,
            buff=0.0,
            stroke_width=2.2,
            max_tip_length_to_length_ratio=0.12,
            color=CYAN,
        )
        tags_to_vector = Arrow(
            tags.get_right() + RIGHT * 0.05,
            embedding_panel[0].get_left() + LEFT * 0.06,
            buff=0.0,
            stroke_width=2.2,
            max_tip_length_to_length_ratio=0.12,
            color=GREEN,
        )

        process = make_process_flow(["离散行为", "抽象特征", "向量表示"])
        process.move_to(DOWN * 3.2)

        self.play(FadeIn(header, shift=DOWN * 0.15), run_time=0.8)
        self.play(FadeIn(assistant, scale=0.92), run_time=0.9)
        self.play(
            LaggedStart(*[FadeIn(badge, shift=UP * 0.15) for badge in behaviors], lag_ratio=0.10),
            FadeIn(behavior_title, shift=UP * 0.08),
            run_time=1.4,
        )
        self.play(LaggedStart(*[Create(arrow) for arrow in arrow_to_assistant], lag_ratio=0.08), run_time=0.9)

        behavior_copies = [badge[0].copy() for badge in behaviors]
        for copy in behavior_copies:
            self.add(copy)
        self.play(
            LaggedStart(
                *[
                    AnimationGroup(
                        copy.animate.move_to(assistant[1].get_center()).scale(0.18).set_opacity(0.15),
                        Flash(assistant[1][2], color=GREEN, flash_radius=0.42, line_length=0.15),
                    )
                    for copy in behavior_copies
                ],
                lag_ratio=0.12,
            ),
            run_time=1.4,
        )
        self.remove(*behavior_copies)

        self.play(
            Create(assistant_to_tags),
            LaggedStart(*[FadeIn(tag, scale=0.85) for tag in tag_items], lag_ratio=0.10),
            FadeIn(feature_title, shift=UP * 0.08),
            run_time=1.4,
        )
        self.play(FadeIn(process, shift=UP * 0.08), run_time=0.6)
        self.play(FadeIn(embedding_panel[0], scale=0.96), FadeIn(embedding_panel[1], shift=UP * 0.08), run_time=0.7)
        self.play(Create(tags_to_vector), run_time=0.4)
        self.play(
            LaggedStart(
                *[TransformFromCopy(tag, row) for tag, row in zip(tag_items, rows)],
                lag_ratio=0.10,
            ),
            FadeIn(vector_title, shift=UP * 0.08),
            run_time=1.4,
        )
        self.play(
            Indicate(behaviors, color=CYAN, scale_factor=1.02),
            Indicate(tags, color=GREEN, scale_factor=1.03),
            Indicate(embedding_panel, color=YELLOW, scale_factor=1.02),
            run_time=1.2,
        )
        self.wait(0.8)


class CosineSimilarityScene(Scene):
    def construct(self):
        header = build_header("余弦相似度", "COSINE SIMILARITY")

        plane = NumberPlane(
            x_range=[-3, 3, 1],
            y_range=[-2.5, 2.5, 1],
            x_length=7.0,
            y_length=5.2,
            background_line_style={
                "stroke_color": GRID_COLOR,
                "stroke_width": 1.0,
                "stroke_opacity": 0.7,
            },
            faded_line_ratio=2,
            axis_config={
                "stroke_color": TEXT_SECONDARY,
                "stroke_width": 1.4,
                "include_numbers": False,
            },
        )
        plane.shift(LEFT * 2.25 + DOWN * 0.18)

        origin = plane.c2p(0, 0)
        user_end = plane.c2p(2.4, 1.55)
        user_vector = Arrow(
            origin,
            user_end,
            buff=0.0,
            stroke_width=6,
            max_tip_length_to_length_ratio=0.12,
            color=CYAN,
        )
        user_label = Text("用户向量 u", font_size=22, color=TEXT_PRIMARY)
        user_label.next_to(user_end, UR, buff=0.16)

        content_specs = [
            ("A", (2.75, 1.85), GREEN),
            ("B", (2.1, 1.25), BLUE),
            ("C", (0.65, 2.35), YELLOW),
            ("D", (1.55, -1.85), ORANGE),
            ("E", (-2.1, 1.05), RED),
        ]
        content_group = VGroup()
        near_group = VGroup()
        far_group = VGroup()
        for index, (name, point, color) in enumerate(content_specs):
            end = plane.c2p(*point)
            line = Arrow(
                origin,
                end,
                buff=0.0,
                stroke_width=3.4,
                max_tip_length_to_length_ratio=0.12,
                color=color,
            )
            dot = Dot(end, radius=0.085, color=color)
            label = Text(name, font_size=18, color=TEXT_PRIMARY, weight=BOLD)
            label.next_to(dot, UR if point[1] >= 0 else DR, buff=0.08)
            item = VGroup(line, dot, label)
            content_group.add(item)
            if index < 2:
                near_group.add(item)
            else:
                far_group.add(item)

        formula_panel = make_formula_panel(
            r"\cos(\theta)=\frac{u\cdot v}{\|u\|\|v\|}",
            "方向越接近，值越大",
        )
        formula_panel.to_corner(UR, buff=0.45).shift(DOWN * 0.22)

        angle = Angle(
            Line(origin, user_end),
            Line(origin, plane.c2p(*content_specs[0][1])),
            radius=0.62,
            color=YELLOW,
            stroke_width=3,
        )
        angle_label = Text("θ 小", font_size=20, color=YELLOW)
        angle_label.next_to(angle.point_from_proportion(0.55), RIGHT, buff=0.10)

        priority_note = Text("越接近，推荐优先级越高", font_size=24, color=TEXT_PRIMARY)
        priority_note.move_to(RIGHT * 3.4 + DOWN * 2.65)

        near_box = SurroundingRectangle(near_group, corner_radius=0.14, buff=0.16, color=GREEN)
        near_box.set_stroke(width=1.8, opacity=0.55)

        self.play(FadeIn(header, shift=DOWN * 0.15), run_time=0.8)
        self.play(Create(plane), FadeIn(formula_panel, shift=LEFT * 0.15), run_time=1.2)
        self.play(GrowArrow(user_vector), FadeIn(user_label, shift=UP * 0.10), run_time=0.9)
        self.play(
            LaggedStart(*[Create(item[0]) for item in content_group], lag_ratio=0.12),
            LaggedStart(*[FadeIn(item[1:]) for item in content_group], lag_ratio=0.12),
            run_time=1.5,
        )
        self.play(
            near_group.animate.set_opacity(1.0),
            far_group.animate.set_opacity(0.22),
            Create(near_box),
            run_time=1.0,
        )
        self.play(Create(angle), FadeIn(angle_label, shift=UP * 0.08), run_time=0.8)
        self.play(
            Indicate(near_group[0], color=GREEN, scale_factor=1.04),
            FadeIn(priority_note, shift=UP * 0.10),
            run_time=1.0,
        )
        self.wait(0.8)


class RecallFunnelScene(Scene):
    def construct(self):
        header = build_header("多路召回", "RECALL FUNNEL")

        source_titles = [("协同过滤", CYAN), ("内容匹配", GREEN), ("热门召回", ORANGE)]
        source_groups = VGroup()
        source_cards = []
        for name, color in source_titles:
            panel = glass_panel(2.2, 1.10, stroke_color=color)
            title = Text(name, font_size=22, color=TEXT_PRIMARY, weight=BOLD).move_to(panel)
            cards = VGroup(
                make_card("候选A", color, width=1.0, height=0.50, title_size=14),
                make_card("候选B", color, width=1.0, height=0.50, title_size=14),
                make_card("候选C", color, width=1.0, height=0.50, title_size=14),
            )
            cards.arrange(RIGHT, buff=-0.30)
            cards.next_to(panel, RIGHT, buff=0.18)
            group = VGroup(panel, title, cards)
            source_groups.add(group)
            source_cards.extend(list(cards))

        source_groups.arrange(DOWN, buff=0.34, aligned_edge=LEFT)
        source_groups.to_edge(LEFT, buff=0.45).shift(DOWN * 0.20)

        top_y = 1.7
        mid_y = 0.2
        low_y = -1.25
        funnel_top = Polygon(
            [-0.6, top_y, 0],
            [3.0, top_y, 0],
            [2.2, mid_y, 0],
            [0.2, mid_y, 0],
            stroke_color=BLUE,
            stroke_width=2.2,
            fill_color=BLUE,
            fill_opacity=0.08,
        )
        funnel_mid = Polygon(
            [0.2, mid_y, 0],
            [2.2, mid_y, 0],
            [1.65, low_y, 0],
            [0.75, low_y, 0],
            stroke_color=GREEN,
            stroke_width=2.2,
            fill_color=GREEN,
            fill_opacity=0.10,
        )
        funnel_bottom = Polygon(
            [0.75, low_y, 0],
            [1.65, low_y, 0],
            [1.42, -2.15, 0],
            [0.98, -2.15, 0],
            stroke_color=YELLOW,
            stroke_width=2.2,
            fill_color=YELLOW,
            fill_opacity=0.12,
        )
        funnel = VGroup(funnel_top, funnel_mid, funnel_bottom)
        funnel.shift(LEFT * 0.10)

        funnel_title = Text("召回漏斗", font_size=26, color=TEXT_PRIMARY, weight=BOLD)
        funnel_title.move_to(funnel_top.get_top() + DOWN * 0.35)
        count_top = Text("10亿", font_size=28, color=TEXT_PRIMARY, weight=BOLD)
        count_mid = Text("100万", font_size=22, color=TEXT_SECONDARY)
        count_bottom = Text("1000", font_size=28, color=YELLOW, weight=BOLD)
        count_top.next_to(funnel_top, UP, buff=0.16)
        count_mid.next_to(funnel_mid, RIGHT, buff=0.18)
        count_bottom.next_to(funnel_bottom, DOWN, buff=0.14)

        candidate_stack = VGroup(
            make_card("内容1", CYAN, width=1.25, height=0.58, title_size=16),
            make_card("内容2", GREEN, width=1.25, height=0.58, title_size=16),
            make_card("内容3", ORANGE, width=1.25, height=0.58, title_size=16),
            make_card("内容4", BLUE, width=1.25, height=0.58, title_size=16),
        )
        candidate_stack.arrange(DOWN, buff=0.10)
        candidate_stack.move_to(funnel_bottom.get_center() + DOWN * 0.25)

        pack_panel = glass_panel(3.0, 2.15, stroke_color=PURPLE)
        pack_panel.move_to(RIGHT * 4.9 + DOWN * 0.20)
        pack_title = Text("候选特征包", font_size=24, color=TEXT_PRIMARY, weight=BOLD)
        pack_title.move_to(pack_panel.get_top() + DOWN * 0.32)
        feature_pack = VGroup(
            make_chip("CF分 0.82", CYAN, font_size=18, min_width=1.9),
            make_chip("内容相似度 0.75", GREEN, font_size=18, min_width=2.6),
            make_chip("热度 0.67", ORANGE, font_size=18, min_width=1.9),
        )
        feature_pack.arrange(DOWN, buff=0.18)
        feature_pack.move_to(pack_panel.get_center() + DOWN * 0.08)
        pack_arrow = Arrow(
            candidate_stack.get_right() + RIGHT * 0.18,
            pack_panel.get_left() + LEFT * 0.04,
            buff=0.0,
            stroke_width=2.4,
            max_tip_length_to_length_ratio=0.12,
            color=PURPLE,
        )
        next_text = Text("送入下一阶段", font_size=22, color=TEXT_SECONDARY)
        next_text.next_to(pack_panel, DOWN, buff=0.16)

        self.play(FadeIn(header, shift=DOWN * 0.15), run_time=0.8)
        self.play(
            LaggedStart(*[FadeIn(group, shift=RIGHT * 0.10) for group in source_groups], lag_ratio=0.14),
            run_time=1.3,
        )
        self.play(
            Create(funnel_top),
            Create(funnel_mid),
            Create(funnel_bottom),
            FadeIn(funnel_title, shift=UP * 0.08),
            FadeIn(count_top),
            FadeIn(count_mid),
            FadeIn(count_bottom),
            run_time=1.2,
        )
        self.play(
            LaggedStart(
                *[TransformFromCopy(card, target) for card, target in zip(source_cards[:4], candidate_stack)],
                lag_ratio=0.07,
            ),
            run_time=1.6,
        )
        self.play(
            FadeIn(pack_panel, scale=0.96),
            FadeIn(pack_title, shift=UP * 0.08),
            Create(pack_arrow),
            run_time=0.9,
        )
        self.play(
            LaggedStart(
                *[TransformFromCopy(card, chip) for card, chip in zip(candidate_stack[:3], feature_pack)],
                lag_ratio=0.10,
            ),
            FadeIn(next_text, shift=UP * 0.08),
            run_time=1.3,
        )
        self.wait(0.8)


class RankingBlackBoxScene(Scene):
    def construct(self):
        header = build_header("排序模型", "RANKING")

        feature_stream = VGroup(
            make_chip("CF分", CYAN, font_size=20, min_width=1.8),
            make_chip("内容相似度", GREEN, font_size=20, min_width=2.2),
            make_chip("完播率", YELLOW, font_size=20, min_width=1.8),
            make_chip("作者权重", PINK, font_size=20, min_width=2.0),
        )
        feature_stream.arrange(DOWN, buff=0.18)
        feature_stream.to_edge(LEFT, buff=0.55).shift(UP * 0.05)
        input_title = Text("输入特征流", font_size=24, color=TEXT_SECONDARY)
        input_title.next_to(feature_stream, UP, buff=0.16)

        box_outer = RoundedRectangle(
            corner_radius=0.24,
            width=3.0,
            height=3.7,
            stroke_color=PURPLE,
            stroke_width=2.4,
            fill_color=BLACK,
            fill_opacity=0.88,
        )
        box_inner = RoundedRectangle(
            corner_radius=0.20,
            width=2.58,
            height=3.22,
            stroke_color=PURPLE,
            stroke_width=1.2,
            fill_opacity=0,
            stroke_opacity=0.35,
        )
        box_title = Text("排序模型", font_size=28, color=TEXT_PRIMARY, weight=BOLD)
        box_title.move_to(box_outer.get_top() + DOWN * 0.42)
        model_box = VGroup(box_outer, box_inner, box_title)
        model_box.move_to(ORIGIN + DOWN * 0.05)

        flow_arrows = VGroup(
            *[
                Arrow(
                    chip.get_right() + RIGHT * 0.10,
                    model_box[0].get_left() + LEFT * 0.02 + UP * (0.72 - 0.46 * i),
                    buff=0.0,
                    stroke_width=2.2,
                    max_tip_length_to_length_ratio=0.12,
                    color=BLUE,
                )
                for i, chip in enumerate(feature_stream)
            ]
        )

        model_names = VGroup(
            Text("LR", font_size=28, color=CYAN, weight=BOLD),
            Text("FM", font_size=28, color=GREEN, weight=BOLD),
            Text("DeepFM", font_size=26, color=YELLOW, weight=BOLD),
            Text("Transformer", font_size=24, color=PINK, weight=BOLD),
        )
        for name in model_names:
            name.move_to(model_box[0].get_center() + DOWN * 0.18)

        output_title = Text("按分数排序", font_size=24, color=TEXT_SECONDARY)
        output_title.move_to(RIGHT * 4.55 + UP * 1.68)
        output_rows = VGroup(
            make_priority_row("候选B", 0.92, GREEN),
            make_priority_row("候选A", 0.78, CYAN),
            make_priority_row("候选C", 0.72, BLUE),
            make_priority_row("候选D", 0.65, ORANGE),
        )
        output_rows.arrange(DOWN, buff=0.16)
        output_rows.move_to(RIGHT * 4.55 + DOWN * 0.18)
        output_box = SurroundingRectangle(output_rows, corner_radius=0.16, buff=0.20, color=BLUE)
        output_box.set_stroke(width=1.8, opacity=0.40)

        case_a = make_card("候选A", CYAN, width=2.55, height=0.86, subtitle="CF高 + 内容低", title_size=18)
        case_b = make_card("候选B", GREEN, width=2.55, height=0.86, subtitle="CF高 + 内容高", title_size=18)
        cases = VGroup(case_a, case_b).arrange(RIGHT, buff=0.34)
        cases.move_to(DOWN * 2.55 + LEFT * 1.1)
        compare_note = Text("多特征联合决定最终分数", font_size=22, color=TEXT_PRIMARY)
        compare_note.move_to(DOWN * 3.28 + RIGHT * 1.25)

        self.play(FadeIn(header, shift=DOWN * 0.15), run_time=0.8)
        self.play(
            LaggedStart(*[FadeIn(chip, shift=RIGHT * 0.12) for chip in feature_stream], lag_ratio=0.10),
            FadeIn(input_title, shift=UP * 0.08),
            run_time=1.2,
        )
        self.play(
            FadeIn(model_box, scale=0.94),
            LaggedStart(*[Create(arrow) for arrow in flow_arrows], lag_ratio=0.08),
            run_time=1.2,
        )
        self.play(
            Succession(
                *[
                    AnimationGroup(FadeIn(name, scale=0.85), Wait(0.12), FadeOut(name, scale=1.08))
                    for name in model_names
                ]
            ),
            run_time=2.6,
        )
        self.play(FadeIn(cases, shift=UP * 0.10), run_time=0.8)
        self.play(
            FadeIn(output_title, shift=UP * 0.08),
            Create(output_box),
            LaggedStart(
                TransformFromCopy(case_b, output_rows[0]),
                TransformFromCopy(case_a, output_rows[1]),
                FadeIn(output_rows[2]),
                FadeIn(output_rows[3]),
                lag_ratio=0.16,
            ),
            run_time=1.6,
        )
        self.play(
            Indicate(output_rows[0], color=GREEN, scale_factor=1.04),
            FadeIn(compare_note, shift=UP * 0.08),
            run_time=1.0,
        )
        self.wait(0.8)


class ReRankingScene(Scene):
    def construct(self):
        header = build_header("重排优化", "RE-RANKING")

        before_title = Text("重排前", font_size=24, color=TEXT_SECONDARY)
        after_title = Text("重排后", font_size=24, color=TEXT_SECONDARY)

        before_items = [
            make_list_card("猫咪拆家", ORANGE),
            make_list_card("猫咪睡觉", ORANGE),
            make_list_card("猫咪洗脸", ORANGE),
            make_list_card("猫咪跑酷", ORANGE),
            make_list_card("猫咪开箱", ORANGE),
        ]
        before_list = VGroup(*before_items).arrange(DOWN, buff=0.14)
        before_frame = SurroundingRectangle(before_list, corner_radius=0.16, buff=0.18, color=ORANGE)
        before_frame.set_stroke(width=1.8, opacity=0.45)
        before_group = VGroup(before_title, before_frame, before_list).arrange(DOWN, buff=0.16)
        before_group.move_to(LEFT * 3.95 + DOWN * 0.35)

        after_items = [
            make_list_card("猫咪拆家", ORANGE),
            make_list_card("猫咪洗脸", ORANGE),
            make_list_card("航天科普", CYAN),
            make_list_card("猫咪跑酷", ORANGE),
            make_list_card("家常美食", GREEN),
        ]
        after_list = VGroup(*after_items).arrange(DOWN, buff=0.14)
        after_frame = SurroundingRectangle(after_list, corner_radius=0.16, buff=0.18, color=GREEN)
        after_frame.set_stroke(width=1.8, opacity=0.45)
        after_group = VGroup(after_title, after_frame, after_list).arrange(DOWN, buff=0.16)
        after_group.move_to(RIGHT * 2.30 + DOWN * 0.35)

        strategy_title = Text("重排策略", font_size=24, color=TEXT_SECONDARY)
        strategies = VGroup(
            make_chip("多样性打散", CYAN, font_size=18, min_width=2.0),
            make_chip("探索插入", GREEN, font_size=18, min_width=1.8),
            make_chip("新作者扶持", YELLOW, font_size=18, min_width=2.0),
            make_chip("风控过滤", RED, font_size=18, min_width=1.8),
        )
        strategies.arrange(DOWN, buff=0.16)
        strategy_panel = VGroup(strategy_title, strategies).arrange(DOWN, aligned_edge=LEFT, buff=0.16)
        strategy_panel.move_to(RIGHT * 5.2 + UP * 0.55)

        rerank_arrow = Arrow(
            before_group.get_right() + RIGHT * 0.10,
            after_group.get_left() + LEFT * 0.08,
            buff=0.0,
            stroke_width=2.6,
            max_tip_length_to_length_ratio=0.12,
            color=BLUE,
        )
        note = Text("不是只按分数排，还要考虑体验和生态", font_size=22, color=TEXT_PRIMARY)
        note.move_to(DOWN * 3.15 + RIGHT * 0.35)

        self.play(FadeIn(header, shift=DOWN * 0.15), run_time=0.8)
        self.play(FadeIn(before_group, shift=RIGHT * 0.12), run_time=1.0)
        self.play(
            LaggedStart(*[FadeIn(chip, shift=LEFT * 0.10) for chip in strategies], lag_ratio=0.10),
            FadeIn(strategy_title, shift=UP * 0.08),
            run_time=1.2,
        )
        self.play(Create(rerank_arrow), FadeIn(after_frame), FadeIn(after_title), run_time=0.7)
        self.play(
            TransformFromCopy(before_list[0], after_list[0]),
            TransformFromCopy(before_list[2], after_list[1]),
            FadeIn(after_list[2], shift=UP * 0.08),
            TransformFromCopy(before_list[3], after_list[3]),
            FadeIn(after_list[4], shift=UP * 0.08),
            run_time=1.4,
        )
        self.play(
            before_group.animate.set_opacity(0.26),
            Indicate(after_group, color=GREEN, scale_factor=1.03),
            FadeIn(note, shift=UP * 0.08),
            run_time=1.2,
        )
        self.wait(0.8)


class FeedbackLoopScene(Scene):
    def construct(self):
        header = build_header("反馈闭环", "FEEDBACK LOOP")

        tags = VGroup(
            make_chip("比赛", CYAN, min_width=1.45),
            make_chip("体育", GREEN, min_width=1.45),
            make_chip("学习", YELLOW, min_width=1.45),
            make_chip("娱乐", PINK, min_width=1.45),
            make_chip("宠物", BLUE, min_width=1.45),
        )
        tags.arrange(RIGHT, buff=0.18)
        tags.to_edge(UP, buff=1.45).shift(RIGHT * 0.65)
        tags_title = Text("兴趣标签动态更新", font_size=24, color=TEXT_SECONDARY)
        tags_title.next_to(tags, UP, buff=0.16)

        recall = make_stage_box("召回", CYAN)
        ranking = make_stage_box("排序", PURPLE)
        rerank = make_stage_box("重排", GREEN)
        stages = VGroup(recall, ranking, rerank).arrange(RIGHT, buff=0.95)
        stages.move_to(DOWN * 0.65 + LEFT * 0.15)

        user_panel = glass_panel(2.25, 2.2, stroke_color=RED)
        user_head = Circle(radius=0.28, stroke_color=TEXT_PRIMARY, stroke_width=2)
        user_head.move_to(user_panel.get_center() + UP * 0.42)
        user_body = Arc(radius=0.55, start_angle=PI, angle=PI, color=TEXT_PRIMARY, stroke_width=2)
        user_body.move_to(user_panel.get_center() + DOWN * 0.12)
        user_title = Text("用户反馈", font_size=24, color=TEXT_PRIMARY, weight=BOLD)
        user_title.move_to(user_panel.get_bottom() + UP * 0.34)
        user_group = VGroup(user_panel, user_head, user_body, user_title)
        user_group.to_edge(RIGHT, buff=0.60).shift(UP * 0.05)

        forward_arrows = VGroup(
            Arrow(recall.get_right() + RIGHT * 0.08, ranking.get_left() + LEFT * 0.08, buff=0.0, stroke_width=2.4, color=CYAN),
            Arrow(ranking.get_right() + RIGHT * 0.08, rerank.get_left() + LEFT * 0.08, buff=0.0, stroke_width=2.4, color=CYAN),
            Arrow(rerank.get_right() + RIGHT * 0.08, user_group.get_left() + LEFT * 0.06, buff=0.0, stroke_width=2.4, color=CYAN),
        )
        loop_arrow = CurvedArrow(
            user_group.get_top() + UP * 0.08 + LEFT * 0.25,
            recall.get_top() + UP * 0.08 + LEFT * 0.15,
            angle=PI / 2.8,
            color=RED,
            stroke_width=3.0,
        )
        loop_label = Text("反馈", font_size=22, color=RED, weight=BOLD)
        loop_label.next_to(loop_arrow.point_from_proportion(0.55), UP, buff=0.10)

        action_click = make_chip("点击", RED, font_size=18, min_width=1.35)
        action_like = make_chip("点赞", RED, font_size=18, min_width=1.35)
        actions = VGroup(action_click, action_like).arrange(DOWN, buff=0.14)
        actions.next_to(user_group, DOWN, buff=0.18)

        flow_note = Text("召回  ->  排序  ->  重排  ->  反馈", font_size=24, color=TEXT_PRIMARY)
        flow_note.move_to(DOWN * 2.95)
        closing_note = Text("越用越懂你", font_size=28, color=TEXT_PRIMARY, weight=BOLD)
        closing_note.move_to(DOWN * 3.35 + RIGHT * 4.75)

        feedback_signal = Dot(color=RED, radius=0.08)
        feedback_signal.move_to(user_group.get_left())

        self.play(FadeIn(header, shift=DOWN * 0.15), run_time=0.8)
        self.play(
            FadeIn(tags_title, shift=UP * 0.08),
            LaggedStart(*[FadeIn(tag, shift=UP * 0.08) for tag in tags], lag_ratio=0.08),
            run_time=1.2,
        )
        self.play(FadeIn(stages, scale=0.95), run_time=0.9)
        self.play(
            LaggedStart(*[Create(arrow) for arrow in forward_arrows], lag_ratio=0.10),
            FadeIn(user_group, scale=0.95),
            run_time=1.2,
        )
        self.play(FadeIn(flow_note, shift=UP * 0.08), run_time=0.6)
        self.play(LaggedStart(*[FadeIn(action, shift=UP * 0.08) for action in actions], lag_ratio=0.12), run_time=0.9)
        self.play(Create(loop_arrow), FadeIn(loop_label, shift=UP * 0.08), run_time=0.9)
        self.add(feedback_signal)
        self.play(MoveAlongPath(feedback_signal, loop_arrow), run_time=1.1)
        self.play(
            tags[0][0].animate.set_fill(color=CYAN, opacity=0.36).set_stroke(color=CYAN, width=2.0),
            tags[0][2].animate.set_color(TEXT_PRIMARY),
            tags[1:].animate.set_opacity(0.38),
            FadeIn(closing_note, shift=UP * 0.08),
            run_time=1.1,
        )
        self.play(Indicate(tags[0], color=CYAN, scale_factor=1.04), run_time=0.7)
        self.wait(0.8)


class SummaryPipelineScene(Scene):
    def construct(self):
        header = build_header("推荐系统总览", "SUMMARY")

        recall_inputs = VGroup(
            make_chip("热门推荐", ORANGE, font_size=18, min_width=1.8),
            make_chip("内容推荐", CYAN, font_size=18, min_width=1.8),
            make_chip("协同过滤", GREEN, font_size=18, min_width=1.8),
        )
        recall_inputs.arrange(DOWN, buff=0.14)

        rank_inputs = VGroup(
            make_chip("用户特征", CYAN, font_size=18, min_width=1.8),
            make_chip("内容特征", PURPLE, font_size=18, min_width=1.8),
            make_chip("场景特征", YELLOW, font_size=18, min_width=1.8),
        )
        rank_inputs.arrange(DOWN, buff=0.14)

        rerank_inputs = VGroup(
            make_chip("多样性", GREEN, font_size=18, min_width=1.6),
            make_chip("公平性", BLUE, font_size=18, min_width=1.6),
            make_chip("安全", RED, font_size=18, min_width=1.6),
        )
        rerank_inputs.arrange(DOWN, buff=0.14)

        recall_box = make_stage_box("召回", CYAN, width=1.95)
        rank_box = make_stage_box("排序", PURPLE, width=1.95)
        rerank_box = make_stage_box("重排", GREEN, width=1.95)
        final_box = make_stage_box("猜你喜欢", YELLOW, width=2.25)

        pipeline = VGroup(recall_box, rank_box, rerank_box, final_box).arrange(RIGHT, buff=1.00)
        pipeline.move_to(DOWN * 0.18 + RIGHT * 0.30)

        recall_inputs.next_to(recall_box, UP, buff=0.45)
        rank_inputs.next_to(rank_box, UP, buff=0.45)
        rerank_inputs.next_to(rerank_box, UP, buff=0.45)

        arrows = VGroup(
            Arrow(recall_box.get_right() + RIGHT * 0.08, rank_box.get_left() + LEFT * 0.08, buff=0.0, stroke_width=2.4, color=CYAN),
            Arrow(rank_box.get_right() + RIGHT * 0.08, rerank_box.get_left() + LEFT * 0.08, buff=0.0, stroke_width=2.4, color=PURPLE),
            Arrow(rerank_box.get_right() + RIGHT * 0.08, final_box.get_left() + LEFT * 0.08, buff=0.0, stroke_width=2.4, color=GREEN),
        )

        input_arrows = VGroup(
            Arrow(recall_inputs.get_bottom() + DOWN * 0.06, recall_box.get_top() + UP * 0.04, buff=0.0, stroke_width=2.0, color=TEXT_SECONDARY),
            Arrow(rank_inputs.get_bottom() + DOWN * 0.06, rank_box.get_top() + UP * 0.04, buff=0.0, stroke_width=2.0, color=TEXT_SECONDARY),
            Arrow(rerank_inputs.get_bottom() + DOWN * 0.06, rerank_box.get_top() + UP * 0.04, buff=0.0, stroke_width=2.0, color=TEXT_SECONDARY),
        )

        summary_note = Text("先找候选，再精排，再优化体验", font_size=24, color=TEXT_PRIMARY)
        summary_note.move_to(DOWN * 3.05)
        final_glow = SurroundingRectangle(final_box, corner_radius=0.22, buff=0.18, color=YELLOW)
        final_glow.set_stroke(width=2.0, opacity=0.45)

        self.play(FadeIn(header, shift=DOWN * 0.15), run_time=0.8)
        self.play(
            LaggedStart(
                *[FadeIn(group, shift=UP * 0.10) for group in [recall_inputs, rank_inputs, rerank_inputs]],
                lag_ratio=0.14,
            ),
            run_time=1.2,
        )
        self.play(
            LaggedStart(*[FadeIn(box, scale=0.95) for box in pipeline], lag_ratio=0.12),
            LaggedStart(*[Create(arrow) for arrow in input_arrows], lag_ratio=0.12),
            run_time=1.4,
        )
        self.play(LaggedStart(*[Create(arrow) for arrow in arrows], lag_ratio=0.12), run_time=1.0)
        self.play(
            Create(final_glow),
            FadeIn(summary_note, shift=UP * 0.08),
            Indicate(final_box, color=YELLOW, scale_factor=1.05),
            run_time=1.1,
        )
        self.wait(0.8)


# Manim CLI 渲染示例：
# manim -pqh recommendation_explainer.py UserProfileEmbeddingScene
# manim -pqh recommendation_explainer.py CosineSimilarityScene
# manim -pqh recommendation_explainer.py RecallFunnelScene
# manim -pqh recommendation_explainer.py RankingBlackBoxScene
# manim -pqh recommendation_explainer.py ReRankingScene
# manim -pqh recommendation_explainer.py FeedbackLoopScene
# manim -pqh recommendation_explainer.py SummaryPipelineScene
