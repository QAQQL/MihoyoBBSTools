from QL_2captcha import captcha_check


def game_captcha(gt: str, challenge: str) -> dict:
    # challenge不要直接用传入的，老格式也还支持，但是建议优先使用新格式
    return captcha_check(gt, challenge, "https://bbs.mihoyo.com/ys")  # 失败返回None 成功返回{"challenge":challenge,"validate":validate}


def bbs_captcha(gt: str, challenge: str) -> dict:
    return captcha_check(gt, challenge, "https://bbs.mihoyo.com/ys")
