# FIFA standard pitch (meters)
FIELD_WIDTH = 105.0
FIELD_HEIGHT = 68.0

KEYPOINT_MAP = {
    0: ("sideline_top_left", (0, 0)),
    9: ("sideline_bottom_left", (0, FIELD_HEIGHT)),
    16: ("sideline_top_right", (FIELD_WIDTH, 0)),
    25: ("sideline_bottom_right", (FIELD_WIDTH, FIELD_HEIGHT)),

    15: ("field_center", (FIELD_WIDTH / 2, FIELD_HEIGHT / 2)),

    11: ("center_line_top", (FIELD_WIDTH / 2, 0)),
    12: ("center_line_bottom", (FIELD_WIDTH / 2, FIELD_HEIGHT)),

    27: ("center_circle_left", (FIELD_WIDTH / 2 - 9.15, FIELD_HEIGHT / 2)),
    28: ("center_circle_right", (FIELD_WIDTH / 2 + 9.15, FIELD_HEIGHT / 2)),
}
