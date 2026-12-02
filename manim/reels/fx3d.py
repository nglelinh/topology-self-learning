"""fx3d.py - lớp 3D "giả" (2.5D) cho reel Manim 1080x1920 của khoá Tô-pô, mở rộng fx_glow.py.

Học theo phong cách reel "One knot, three shadows": hộp góc ba bức tường màu có lưới, ống 3D trắng có bóng đổ
(shading) và che khuất đúng chỗ giao, bóng chiếu vuông góc lên ba bức tường, camera bay tới các mặt xy/xz/yz,
HUD cố định với đồ thị thành phần x(t), y(t), z(t).

Vì sao không dùng ThreeDScene/Surface: renderer Cairo vẽ Surface hàng nghìn mảnh rất chậm và hay sai thứ tự sâu ở
chỗ giao; OpenGL thì khó khoá HUD và không ổn định khi render headless. Ở đây tự chiếu trực giao bằng numpy
(OrthoCam), rồi vẽ ống thành các khúc ngắn, mỗi khúc gồm nhiều nét chồng (viền tối -> thân -> sáng -> điểm sáng
lệch về phía nguồn sáng), sắp theo độ sâu (painter). Nhờ vậy chỗ trên/dưới luôn đúng, nhanh, và mọi thứ chỉ là
hàm của thời gian T (giây) => xem trước một khung bằng FX_T, render lại không lệch pha.

API chính
  OrthoCam(theta, el, scale, cx, cy)   camera trực giao; .project(P) -> (x_màn, y_màn, độ sâu); VIEWS
  cam_at(keys, T)                      camera nội suy mượt giữa các khoá [(t, pose), ...]
  CornerBox(lims)                      hộp góc 3 tường (yz đỏ, xz vàng, sàn xy xanh ngọc); .build(cam), .shadow(P, plane)
  glow_line(pts, color, width, ...)    nét phát sáng 2D (quầng + lõi)
  tube(P, cam, width, ...)             ống 3D sắp độ sâu, kiểu "tube" (bóng đổ) hoặc "diagram" (sơ đồ nút có khe hở)
  resample_closed / resample_open      lấy mẫu đều theo độ dài cung (bút chạy đều)
  crossings(P, cam, closed)            các giao điểm của hình chiếu: chỉ số hai nhánh, điểm, nhánh nào ở trên
  CompGraph                            đồ thị thành phần nhỏ trong HUD (đường mờ + phần đã chạy + vùng tô + chấm)
  Caption / captions(scene, t, items)  dòng chữ đổi mờ dần theo thời gian
  TimelineScene                        khung cảnh: nền gradient + sao, một ValueTracker t, hàm frame(T)
"""
import os
import numpy as np
from manim import *
from manim.constants import CapStyleType, LineJointType
from fx_glow import (spectral, spectral_n, smooth, glow_dot, PathFollower, BLOOM_VF, SPECTRAL_STOPS)

config.pixel_width, config.pixel_height = 1080, 1920
config.frame_width, config.frame_height = 9, 16      # 1 đơn vị = 120 px
config.frame_rate = 30
BG = "#05070d"
config.background_color = BG
FONT = "Arial"                 # máy dựng không có DejaVu/dvisvgm: dùng Text + Arial, không MathTex
SERIF = "Times New Roman"
INK, MUTED = "#e8eaf2", "#8a90a2"
WALL = {"yz": "#ef6461", "xz": "#f2b84b", "xy": "#2fd3c8"}
TRI = ["#ff6f91", "#5ad8ff", "#ffd166"]   # ba màu cho tô 3 màu


def sstep(x):
    """smootherstep 0..1."""
    x = min(max(x, 0.0), 1.0)
    return x * x * x * (x * (6 * x - 15) + 10)


def window(T, t0, t1, fade=0.4):
    """1 trong [t0, t1], mờ vào/ra trong `fade` giây ở hai đầu, 0 ngoài khoảng."""
    if T < t0 - 1e-9 or T > t1 + fade:
        return 0.0
    a = sstep((T - t0) / fade) if fade > 0 else 1.0
    b = 1.0 - sstep((T - t1) / fade) if fade > 0 else 1.0
    return min(a, b)


def ramp(T, t0, t1):
    """0 trước t0, 1 sau t1, smootherstep ở giữa."""
    if t1 <= t0:
        return 1.0 if T >= t1 else 0.0
    return sstep((T - t0) / (t1 - t0))


# ------------------------------------------------------------------ camera
class OrthoCam:
    """Camera trực giao. theta = phương vị (độ), el = độ cao (độ). Trục màn hình:
    phải r = (-sin th, cos th, 0); lên u = (-sin el cos th, -sin el sin th, cos el); hướng tới camera d.
    el = 90, th = -90: nhìn từ trên (mặt xy, x sang phải, y lên); el = 0, th = -90: nhìn từ trước (xz);
    el = 0, th = 0: nhìn từ bên (yz). Độ sâu = P·d (lớn hơn = gần camera hơn)."""

    def __init__(self, theta=-52.0, el=24.0, scale=0.72, cx=0.0, cy=1.0):
        self.theta, self.el, self.scale, self.cx, self.cy = float(theta), float(el), float(scale), float(cx), float(cy)

    def basis(self):
        th, el = np.radians(self.theta), np.radians(self.el)
        r = np.array([-np.sin(th), np.cos(th), 0.0])
        u = np.array([-np.sin(el) * np.cos(th), -np.sin(el) * np.sin(th), np.cos(el)])
        d = np.array([np.cos(el) * np.cos(th), np.cos(el) * np.sin(th), np.sin(el)])
        return r, u, d

    def project(self, P):
        P = np.atleast_2d(np.asarray(P, float))
        r, u, d = self.basis()
        out = np.empty((len(P), 3))
        out[:, 0] = P @ r * self.scale + self.cx
        out[:, 1] = P @ u * self.scale + self.cy
        out[:, 2] = P @ d
        return out

    def screen(self, P):
        """Chỉ toạ độ màn hình (z = 0), dùng làm điểm cho VMobject."""
        S = self.project(P)
        S[:, 2] = 0.0
        return S

    def pose(self):
        return (self.theta, self.el, self.scale, self.cx, self.cy)


VIEWS = {"corner": (-52.0, 24.0), "xy": (-90.0, 90.0), "xz": (-90.0, 0.0), "yz": (0.0, 0.0)}


def pose_of(view, scale=0.72, cx=0.0, cy=1.0):
    th, el = VIEWS[view] if isinstance(view, str) else view
    return (th, el, scale, cx, cy)


def cam_at(keys, T):
    """keys = [(t, pose), ...] tăng dần theo t; pose = (theta, el, scale, cx, cy). Giữ nguyên ngoài khoảng,
    nội suy smootherstep giữa hai khoá liên tiếp (lặp lại cùng pose ở hai mốc = đứng yên)."""
    if T <= keys[0][0]:
        return OrthoCam(*keys[0][1])
    for (t0, p0), (t1, p1) in zip(keys, keys[1:]):
        if T <= t1:
            s = sstep((T - t0) / max(t1 - t0, 1e-9))
            return OrthoCam(*[a + (b - a) * s for a, b in zip(p0, p1)])
    return OrthoCam(*keys[-1][1])


# ------------------------------------------------------------------ hình học đường cong
def resample_closed(fn, n=600, dense=6000):
    """Lấy n điểm cách đều theo độ dài cung của đường cong khép kín fn(t), t trong [0, 2π). Trả (P, tpar)."""
    t = np.linspace(0, 2 * np.pi, dense + 1)
    Q = np.array([fn(x) for x in t])
    s = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(Q, axis=0), axis=1))])
    target = np.linspace(0, s[-1], n + 1)[:-1]
    tp = np.interp(target, s, t)
    return np.array([fn(x) for x in tp]), tp


def resample_open(P, n=300):
    P = np.asarray(P, float)
    s = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))])
    target = np.linspace(0, s[-1], n)
    return np.stack([np.interp(target, s, P[:, k]) for k in range(3)], axis=1)


def crossings(P, cam, closed=True, skip=3):
    """Giao điểm của hình chiếu (theo cam) của đường gấp khúc P. Trả list dict:
    a, b = chỉ số thực (vị trí trên hai nhánh, a < b), pt = điểm màn hình, over = 'a' hoặc 'b' (nhánh gần camera hơn)."""
    S = cam.project(P)
    n = len(P)
    idx = np.arange(n if closed else n - 1)
    A = S[idx, :2]
    B = S[(idx + 1) % n, :2]
    out = []
    for i in idx:
        j = idx[idx > i + skip]
        if closed:
            j = j[(n - (j - i)) > skip]
        if len(j) == 0:
            continue
        p, r = A[i], B[i] - A[i]
        q, s = A[j], B[j] - A[j]
        den = r[0] * s[:, 1] - r[1] * s[:, 0]
        ok = np.abs(den) > 1e-12
        qp = q - p
        tt = np.where(ok, (qp[:, 0] * s[:, 1] - qp[:, 1] * s[:, 0]) / np.where(ok, den, 1), -1)
        uu = np.where(ok, (qp[:, 0] * r[1] - qp[:, 1] * r[0]) / np.where(ok, den, 1), -1)
        hit = ok & (tt >= 0) & (tt < 1) & (uu >= 0) & (uu < 1)
        for k in np.nonzero(hit)[0]:
            jj = j[k]
            da = S[i, 2] + tt[k] * (S[(i + 1) % n, 2] - S[i, 2])
            db = S[jj, 2] + uu[k] * (S[(jj + 1) % n, 2] - S[jj, 2])
            out.append(dict(a=i + tt[k], b=jj + uu[k], pt=np.array([*(p + tt[k] * r), 0.0]),
                            over="a" if da > db else "b", da=da, db=db))
    return out


def arcs_from_crossings(cr, n):
    """Cung của sơ đồ nút: đoạn giữa hai lần đi dưới liên tiếp. Trả mảng nhãn cung cho từng điểm 0..n-1."""
    unders = sorted((c["b"] if c["over"] == "a" else c["a"]) for c in cr)
    lab = np.zeros(n, int)
    if not unders:
        return lab, 1
    for i in range(n):
        k = int(np.searchsorted(unders, i, side="right")) - 1
        lab[i] = k % len(unders)
    return lab, len(unders)


# ------------------------------------------------------------------ nét vẽ
def _vm(pts, color, width, opacity, cap=CapStyleType.ROUND):
    m = VMobject()
    m.set_points_as_corners(pts)
    m.set_stroke(color, width, opacity)
    m.set_fill(opacity=0)
    m.set_cap_style(cap)
    m.joint_type = LineJointType.ROUND
    return m


def glow_line(pts, color=WHITE, width=2.4, opacity=1.0, glow=(9.0, 0.10, 5.0, 0.18), core=True):
    """Nét phát sáng: hai lớp quầng rộng mờ + lõi. pts là các điểm màn hình."""
    if len(pts) < 2 or opacity <= 0.003:
        return VGroup()
    g = VGroup()
    if glow:
        g.add(_vm(pts, color, glow[0], glow[1] * opacity), _vm(pts, color, glow[2], glow[3] * opacity))
    if core:
        g.add(_vm(pts, color, width, opacity))
    return g


def _shade(c, k):
    """Nhân độ sáng màu c với k (k>1 pha trắng)."""
    c = ManimColor(c)
    if k <= 1:
        return interpolate_color(ManimColor(BG), c, max(k, 0.0))
    return interpolate_color(c, ManimColor(WHITE), min(k - 1, 1.0))


# lớp vẽ ống: (bề rộng theo W, hệ số sáng, độ đục, dịch về phía sáng theo W)
TUBE_LAYERS = [(2.7, 1.0, 0.045, 0), (1.75, 1.0, 0.07, 0), (1.0, 0.22, 1.0, 0), (0.86, 0.50, 1.0, 0),
               (0.66, 0.72, 1.0, 0.04), (0.44, 0.90, 1.0, 0.08), (0.17, 1.45, 1.0, 0.20)]
DIAGRAM_LAYERS = [(3.6, "bg", 1.0, 0), (1.0, 1.0, 1.0, 0)]
LIGHT = np.array([-0.55, 0.84])     # hướng sáng trên màn hình (trên-trái)


def tube(P, cam, width=0.17, colors=WHITE, u1=1.0, closed=True, chunk=7, style="tube", opacity=1.0,
         depth_shade=0.18, extras=None, bg=BG, return_items=False):
    """Ống 3D dọc đường gấp khúc P (N x 3, nên lấy mẫu đều). width = bề rộng trên màn hình (đơn vị khung).
    colors: một màu hoặc list màu theo từng điểm. u1 in [0,1]: chỉ vẽ phần đã chạy tới (bút vẽ dần).
    style "tube": bóng đổ trụ; "diagram": sơ đồ nút (nét + vệt nền xoá nhánh dưới tạo khe hở).
    extras: list (độ sâu, mobject) xen vào cùng thứ tự sâu (chấm, đường chiếu...)."""
    P = np.asarray(P, float)
    n = len(P)
    if closed:
        P = np.vstack([P, P[:1]])
    m_tot = (len(P) - 1)
    m_end = u1 * m_tot
    if m_end <= 0.05:
        items = list(extras or [])
    else:
        k_full = int(np.floor(m_end))
        pts = P[:k_full + 1]
        if m_end - k_full > 1e-6 and k_full < m_tot:
            pts = np.vstack([pts, P[k_full] + (m_end - k_full) * (P[k_full + 1] - P[k_full])])
        S = cam.project(pts)
        dep = S[:, 2]
        span = max(np.ptp(cam.project(P)[:, 2]), 1e-6)
        dmin = cam.project(P)[:, 2].min()
        cols = [colors] * n if isinstance(colors, (str, ManimColor)) else list(colors)
        layers = TUBE_LAYERS if style == "tube" else DIAGRAM_LAYERS
        W = width * 100.0       # stroke_width (1 = 0.01 đơn vị)
        items = list(extras or [])
        nseg = len(S) - 1
        glow = [ly for ly in layers if ly[0] > 1.5 and ly[1] != "bg"]
        core = [ly for ly in layers if not (ly[0] > 1.5 and ly[1] != "bg")]
        # quầng sáng: vẽ liền một nét bên dưới mọi khúc (không bị lốm đốm ở mối nối)
        under = VGroup()
        xy_all = S.copy()
        xy_all[:, 2] = 0
        if glow:
            gcol = cols[0] if len(set(map(str, cols))) == 1 else WHITE
            for wf, kf, op, off in glow:
                under.add(_vm(xy_all, _shade(gcol, kf), wf * W, op * opacity))
        # mỗi lớp lõi có độ lùi riêng ở hai đầu khúc: lớp ngoài ngắn hơn lớp trong, nên mép cắt (butt) của lớp
        # ngoài luôn nằm dưới lớp trong cùng khúc hoặc trên lớp cùng màu của khúc bên cạnh => không lộ đường nối.
        OV = 4
        offs = [min(2, max(0, (len(core) - 2 - li))) if core[li][1] != "bg" else 1 for li in range(len(core))]
        for c0 in range(0, nseg, chunk):
            c1 = min(c0 + chunk + OV, nseg)
            if c1 - c0 < 1:
                continue
            d = float(dep[c0:c1 + 1].mean())
            fshade = 1.0 - depth_shade * (1.0 - (d - dmin) / span)
            base = cols[min((c0 + chunk // 2), n - 1) % n]
            xy = xy_all
            tg = np.gradient(xy[:, :2], axis=0)
            tg /= np.linalg.norm(tg, axis=1, keepdims=True) + 1e-12
            nrm = np.stack([-tg[:, 1], tg[:, 0]], axis=1)
            sgn = np.sign(nrm @ LIGHT)
            sgn[sgn == 0] = 1
            nrm *= sgn[:, None]
            grp = VGroup()
            for li, (wf, kf, op, off) in enumerate(core):
                o = offs[li]
                a0 = c0 + (o if c0 > 0 or closed and u1 >= 1 else 0)
                a1 = c1 - (o if c1 < nseg or closed and u1 >= 1 else 0)
                if a1 - a0 < 1:
                    continue
                q = xy[a0:a1 + 1]
                if kf == "bg":
                    col = bg
                else:
                    col = _shade(base, kf * fshade if kf <= 1 else kf)
                if off:
                    q = q.copy()
                    q[:, :2] += nrm[a0:a1 + 1] * off * width
                cap = CapStyleType.BUTT
                grp.add(_vm(q, col, wf * W, op * opacity, cap))
            items.append((d, grp))
        items.insert(0, (-1e9, under))
    items.sort(key=lambda it: it[0])
    if return_items:
        return items
    return VGroup(*[m for _, m in items])


def pen_head(pt, color=WHITE, size=1.0):
    return glow_dot(pt, color, radius=0.045 * size, halo=0.20 * size, layers=7, peak=0.6)


# ------------------------------------------------------------------ hộp góc
class CornerBox:
    """Ba bức tường ở phía xa của hộp: yz tại x = xmin (đỏ), xz tại y = ymax (vàng), sàn xy tại z = zmin (xanh ngọc).
    Hợp với camera ở góc phần tám x>0, y<0, z>0 (theta trong [-90, 0], el >= 0)."""

    def __init__(self, lims=((-3.3, 3.3), (-3.3, 3.3), (-2.5, 2.5)), n=6, colors=None):
        self.lims = np.array(lims, float)
        self.n = n
        self.colors = colors or WALL

    def corners(self, name):
        (x0, x1), (y0, y1), (z0, z1) = self.lims
        if name == "yz":
            return np.array([[x0, y0, z0], [x0, y1, z0], [x0, y1, z1], [x0, y0, z1]])
        if name == "xz":
            return np.array([[x0, y1, z0], [x1, y1, z0], [x1, y1, z1], [x0, y1, z1]])
        return np.array([[x0, y0, z0], [x1, y0, z0], [x1, y1, z0], [x0, y1, z0]])

    def normal(self, name):
        return {"yz": np.array([1.0, 0, 0]), "xz": np.array([0, -1.0, 0]), "xy": np.array([0, 0, 1.0])}[name]

    def facing(self, cam, name):
        return abs(float(self.normal(name) @ cam.basis()[2]))

    def shadow(self, P, plane):
        Q = np.array(P, float).copy()
        (x0, x1), (y0, y1), (z0, z1) = self.lims
        eps = 0.01
        if plane == "yz":
            Q[:, 0] = x0 + eps
        elif plane == "xz":
            Q[:, 1] = y1 - eps
        else:
            Q[:, 2] = z0 + eps
        return Q

    def build(self, cam, opacity=1.0, fill=0.13, grid=0.20, edge=0.9, walls=("yz", "xz", "xy")):
        g = VGroup()
        if opacity <= 0.003:
            return g
        for name in walls:
            C = self.corners(name)
            col = self.colors[name]
            f = self.facing(cam, name)
            S = cam.screen(C)
            poly = Polygon(*S, stroke_width=0, fill_color=col, fill_opacity=fill * opacity * (0.35 + 0.65 * f))
            g.add(poly)
            for k in range(1, self.n):
                a = k / self.n
                for (p, q) in ((C[0] + a * (C[1] - C[0]), C[3] + a * (C[2] - C[3])),
                               (C[0] + a * (C[3] - C[0]), C[1] + a * (C[2] - C[1]))):
                    g.add(_vm(cam.screen([p, q]), col, 1.1, grid * opacity * (0.3 + 0.7 * f)))
            border = np.vstack([S, S[:1]])
            g.add(glow_line(border, col, 2.2, edge * opacity, glow=(8.0, 0.08, 4.0, 0.15)))
        return g


# ------------------------------------------------------------------ HUD
class CompGraph:
    """Đồ thị nhỏ f(t), t in [0, 2π] tại tâm `center`, rộng w cao h. build(u) vẽ phần đã chạy tới u in [0,1]."""

    def __init__(self, f, label, color, center, w=2.5, h=0.75, n=160):
        self.t = np.linspace(0, 2 * np.pi, n)
        v = np.array([f(x) for x in self.t])
        amp = max(np.abs(v).max(), 1e-9)
        self.c = np.array([*center, 0.0][:3], float)
        self.pts = np.stack([self.c[0] - w / 2 + w * self.t / (2 * np.pi), self.c[1] + v / amp * h / 2, np.zeros(n)], 1)
        self.w, self.h, self.color = w, h, color
        self.label = Text(label, font=SERIF, font_size=19, color=color, slant=ITALIC).move_to(self.c + UP * (h / 2 + 0.3))

    def build(self, u, opacity=1.0):
        g = VGroup()
        if opacity <= 0.003:
            return g
        base = np.array([[self.c[0] - self.w / 2, self.c[1], 0], [self.c[0] + self.w / 2, self.c[1], 0]])
        g.add(_vm(base, MUTED, 1.0, 0.5 * opacity))
        g.add(_vm(self.pts, self.color, 1.4, 0.35 * opacity))
        k = int(round(u * (len(self.pts) - 1)))
        if k >= 1:
            seg = self.pts[:k + 1]
            area = np.vstack([seg, [[seg[-1, 0], self.c[1], 0], [seg[0, 0], self.c[1], 0]]])
            g.add(Polygon(*area, stroke_width=0, fill_color=WHITE, fill_opacity=0.12 * opacity))
            g.add(glow_line(seg, WHITE, 2.4, opacity, glow=(7.0, 0.07, 3.5, 0.15)))
            g.add(glow_dot(seg[-1], WHITE, radius=0.035, halo=0.11, layers=5, peak=0.5).set_opacity(opacity))
        return g


class Caption(Text):
    """Dòng chữ hiện trong [t0, t1] (mờ vào/ra)."""

    def __init__(self, text, t0, t1, y=5.75, color=INK, size=24, font=FONT, fade=0.45, x=0.0, **kw):
        super().__init__(text, font=font, font_size=size, color=color, **kw)
        if self.width > 8.2:
            self.scale_to_fit_width(8.2)
        self.move_to([x, y, 0])
        self.t0, self.t1, self.fade = t0, t1, fade

    def attach(self, t):
        def upd(m):
            m.set_opacity(window(t.get_value(), m.t0, m.t1, m.fade))
        self.add_updater(upd)
        upd(self)
        return self


def captions(t, items, **kw):
    """items: list (t0, t1, chữ[, màu]). Trả VGroup các Caption đã gắn updater."""
    g = VGroup()
    for it in items:
        t0, t1, s = it[:3]
        col = it[3] if len(it) > 3 else kw.get("color", INK)
        g.add(Caption(s, t0, t1, color=col, **{k: v for k, v in kw.items() if k != "color"}).attach(t))
    return g


# ------------------------------------------------------------------ cảnh nền
def background(seed=7, stars=170):
    """Nền gradient xanh đen toả tròn + họa tiết sao mờ (tĩnh)."""
    # đủ độ phân giải khung + dither ±1 mức: gradient tối 8 bit không còn thành các dải (banding) sau khi nén
    H, W = 1920, 1080
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    r = np.sqrt(((xx - W / 2) / (W / 2)) ** 2 + ((yy - H * 0.42) / (H / 2)) ** 2)
    k = np.clip(1 - r / 1.25, 0, 1) ** 1.6
    c0, c1 = np.array([5, 7, 13], np.float32), np.array([18, 26, 46], np.float32)
    dith = np.random.default_rng(seed + 1).random((H, W, 1), dtype=np.float32) * 1.6 - 0.3
    img = np.clip(c0[None, None, :] + (c1 - c0)[None, None, :] * k[..., None] + dith, 0, 255).astype(np.uint8)
    im = ImageMobject(img)
    im.set_resampling_algorithm(RESAMPLING_ALGORITHMS["nearest"])
    im.stretch_to_fit_width(9.02).stretch_to_fit_height(16.02).move_to(ORIGIN)
    rng = np.random.default_rng(seed)
    st = VGroup(*[Dot([rng.uniform(-4.4, 4.4), rng.uniform(-7.9, 7.9), 0], radius=rng.uniform(0.006, 0.018),
                      color=WHITE, fill_opacity=rng.uniform(0.08, 0.38)) for _ in range(stars)])
    return im, st


class TimelineScene(Scene):
    """Mọi thứ là hàm của T (giây). Lớp con đặt TOTAL, viết overlays(t) -> list mobject cố định (chữ, có updater)
    và frame(T) -> VGroup phần hình động. FX_T=giây: chỉ dựng một khung (dùng với manim -s).
    FX_RANGE=a,b: chỉ render đoạn [a, b] (thử nhanh)."""
    TOTAL = 10.0

    def overlays(self, t):
        return []

    def frame(self, T):
        return VGroup()

    def construct(self):
        t = self.t = ValueTracker(0.0)
        im, st = background()
        self.add(im, st)
        dyn = VGroup()

        def redraw(m):                      # thay con trực tiếp (nhanh hơn always_redraw/become rất nhiều)
            m.submobjects = list(self.frame(t.get_value()).submobjects)
        dyn.add_updater(redraw)
        redraw(dyn)
        self.add(dyn)
        for m in self.overlays(t):
            self.add(m)
        pt = os.environ.get("FX_T")
        if pt is not None:
            t.set_value(float(pt))
            for m in self.mobjects:
                m.update(0)
            return
        a, b = 0.0, self.TOTAL
        if os.environ.get("FX_RANGE"):
            a, b = map(float, os.environ["FX_RANGE"].split(","))
        t.set_value(a)
        self.play(t.animate.set_value(b), run_time=b - a, rate_func=linear)


def ring_pulse(pt, T, t0, color=WHITE, r_max=0.62, dur=1.0):
    """Vòng sáng toả ra + đĩa chớp tại pt, bắt đầu lúc t0 (theo T), dài dur giây. Trả VGroup (rỗng ngoài khoảng)."""
    dt = T - t0
    g = VGroup()
    if dt < 0 or dt > dur:
        return g
    x = dt / dur
    r = 0.1 + (r_max - 0.1) * smooth(x) ** 0.6
    g.add(Circle(radius=r, stroke_color=color, stroke_width=3.0, fill_opacity=0).set_stroke(opacity=0.85 * (1 - x) ** 2).move_to(pt))
    g.add(Circle(radius=r * 0.55, stroke_width=0, fill_color=color, fill_opacity=0.28 * (1 - smooth(x * 1.4)) ** 2).move_to(pt))
    return g


def min_self_distance(Q, exclude=0.9, closed=True):
    """Khoảng cách nhỏ nhất giữa hai điểm của đường gấp khúc cách nhau (theo độ dài cung) hơn `exclude`.
    Dùng để kiểm tra một phép biến dạng không làm sợi dây tự cắt (lớn hơn đường kính ống là an toàn)."""
    Q = np.asarray(Q, float)
    R = np.vstack([Q, Q[:1]]) if closed else Q
    L = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(R, axis=0), axis=1))])[:len(Q)]
    tot = L[-1] + (np.linalg.norm(Q[-1] - Q[0]) if closed else 0)
    I, J = np.triu_indices(len(Q), 1)
    d = np.abs(L[I] - L[J])
    if closed:
        d = np.minimum(d, tot - d)
    m = d > exclude
    return float(np.linalg.norm(Q[I[m]] - Q[J[m]], axis=1).min())
