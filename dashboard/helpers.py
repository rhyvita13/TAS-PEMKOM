"""Pembantu bersama: parsing fungsi aman (tanpa eval mentah) dan utilitas plot."""
import re
import numpy as np
import sympy as sp
import streamlit as st
from sympy.parsing.sympy_parser import (parse_expr, standard_transformations,
                                        implicit_multiplication_application, convert_xor)

x, y, t, z = sp.symbols("x y t z", real=True)
_TRANS = standard_transformations + (implicit_multiplication_application, convert_xor)

_NAMES = {
    "sin": sp.sin, "cos": sp.cos, "tan": sp.tan, "cot": sp.cot, "sec": sp.sec, "csc": sp.csc,
    "asin": sp.asin, "acos": sp.acos, "atan": sp.atan, "arcsin": sp.asin, "arccos": sp.acos,
    "arctan": sp.atan, "sinh": sp.sinh, "cosh": sp.cosh, "tanh": sp.tanh,
    "exp": sp.exp, "ln": sp.log, "log": sp.log, "sqrt": sp.sqrt, "abs": sp.Abs, "Abs": sp.Abs,
    "floor": sp.floor, "ceil": sp.ceiling, "sign": sp.sign, "pi": sp.pi, "e": sp.E, "E": sp.E,
    "oo": sp.oo, "inf": sp.oo,
    "x": x, "y": y, "t": t, "z": z,
}
_GLOBALS = {"__builtins__": {}, "Integer": sp.Integer, "Float": sp.Float, "Rational": sp.Rational,
            "Symbol": sp.Symbol, "Function": sp.Function}
_GLOBALS_RAW = dict(_GLOBALS, Add=sp.Add, Mul=sp.Mul, Pow=sp.Pow)
_BAD = re.compile(r"__|\bimport\b|\bexec\b|\beval\b|\bopen\b|[;\[\]{}`\\\"'@#$]|\bos\b|\bsys\b|\blambda\b|\.\s*[A-Za-z_]|\d{16,}")


def parse_expr_safe(text, extra=None):
    """Ubah teks menjadi ekspresi sympy. Melempar ValueError bila tidak valid."""
    text = (text or "").strip()
    if not text:
        raise ValueError("Ekspresi kosong.")
    if len(text) > 200 or _BAD.search(text):
        raise ValueError("Ekspresi mengandung karakter atau kata yang tidak diizinkan.")
    env = dict(_NAMES)
    if extra:
        env.update(extra)
    src = text.replace("^", "**")
    try:
        # parse tanpa evaluasi dulu agar pangkat raksasa (mis. 9**9**9) tidak dihitung
        raw = parse_expr(src, local_dict=env, global_dict=_GLOBALS_RAW,
                         transformations=_TRANS, evaluate=False)
    except Exception as exc:
        raise ValueError(f"Tidak dapat membaca ekspresi: {exc}") from None
    if not isinstance(raw, sp.Basic):
        raise ValueError("Ekspresi tidak valid.")
    _check_size(raw)
    try:
        expr = parse_expr(src, local_dict=env, global_dict=_GLOBALS, transformations=_TRANS)
    except Exception as exc:
        raise ValueError(f"Tidak dapat membaca ekspresi: {exc}") from None
    if not isinstance(expr, sp.Basic):
        raise ValueError("Ekspresi tidak valid.")
    if expr.has(sp.zoo, sp.nan):
        raise ValueError("Ekspresi tidak terdefinisi (mis. pembagian dengan nol).")
    if expr.has(sp.I):
        raise ValueError("Ekspresi menghasilkan bilangan kompleks.")
    return expr


_MAX_EXP = 1000


def _check_size(raw):
    """Tolak pangkat numerik yang terlalu besar atau bertingkat sebelum dievaluasi."""
    for node in sp.preorder_traversal(raw):
        if isinstance(node, sp.Pow):
            ex = node.exp
            if ex.is_Number:
                if abs(ex) > _MAX_EXP:
                    raise ValueError(f"Pangkat terlalu besar (maksimal {_MAX_EXP}).")
            elif ex.is_number and any(isinstance(a, sp.Pow) for a in sp.preorder_traversal(ex)):
                raise ValueError("Pangkat bertingkat dengan angka tidak diizinkan.")


def _real(r):
    """Hasil kompleks/tak terdefinisi menjadi NaN agar plot tidak crash."""
    r = np.asarray(r)
    if np.iscomplexobj(r):
        r = np.where(np.abs(r.imag) < 1e-12, r.real, np.nan)
    try:
        return r.astype(float)
    except (TypeError, ValueError):
        return np.full(r.shape, np.nan)


def make_func(text, var=None):
    """Kembalikan (expr, f) dengan f(array)->array numerik."""
    var = var or x
    expr = parse_expr_safe(text)
    extra = expr.free_symbols - {var}
    if extra:
        raise ValueError("Hanya variabel " + str(var) + " yang diizinkan, ditemukan: "
                         + ", ".join(sorted(map(str, extra))))
    try:
        fn = sp.lambdify(var, expr, modules=["numpy", {"Abs": np.abs}])
    except Exception as exc:
        raise ValueError(f"Fungsi tidak dapat dihitung: {exc}") from None

    def f(v):
        v = np.asarray(v, dtype=float)
        with np.errstate(all="ignore"):
            r = _real(fn(v))
        return np.broadcast_to(r, v.shape).copy()
    return expr, f


def make_func2(text):
    expr = parse_expr_safe(text)
    extra = expr.free_symbols - {x, y}
    if extra:
        raise ValueError("Hanya variabel x dan y yang diizinkan.")
    try:
        fn = sp.lambdify((x, y), expr, modules="numpy")
    except Exception as exc:
        raise ValueError(f"Fungsi tidak dapat dihitung: {exc}") from None

    def f(a, b):
        a = np.asarray(a, dtype=float)
        with np.errstate(all="ignore"):
            r = _real(fn(a, b))
        return np.broadcast_to(r, a.shape).copy()
    return expr, f


def fun_input(label="f(x) =", default="x**2 - 2", key=None, var=None):
    """Input fungsi; mengembalikan (expr, f) atau (None, None) setelah st.error."""
    s = st.text_input(label, default, key=key)
    try:
        return make_func(s, var)
    except ValueError as exc:
        st.error(str(exc))
        return None, None


def num_pair(label, a, b, key):
    c1, c2 = st.columns(2)
    lo = c1.number_input(label + " (awal)", value=float(a), key=key + "_a")
    hi = c2.number_input(label + " (akhir)", value=float(b), key=key + "_b")
    if lo >= hi:
        st.error("Batas awal harus lebih kecil dari batas akhir.")
        return None
    return lo, hi


def fig_ax(w=7, h=4):
    import matplotlib.pyplot as plt
    fig, ax = plt.subplots(figsize=(w, h))
    ax.grid(alpha=.3)
    ax.axhline(0, color="k", lw=.6)
    ax.axvline(0, color="k", lw=.6)
    return fig, ax


def show(fig):
    import matplotlib.pyplot as plt
    st.pyplot(fig)
    plt.close(fig)


def header(title, bab, desc=""):
    st.title(title)
    st.caption("Rujukan: " + bab)
    if desc:
        st.write(desc)


def euler_rk4(F, y0, T, n):
    ts = np.linspace(0, T, n + 1); h = T / n
    ye = np.empty(n + 1); yr = np.empty(n + 1); ye[0] = yr[0] = y0
    for i in range(n):
        ye[i + 1] = ye[i] + h * F(ts[i], ye[i])
        k1 = F(ts[i], yr[i]); k2 = F(ts[i] + h / 2, yr[i] + h / 2 * k1)
        k3 = F(ts[i] + h / 2, yr[i] + h / 2 * k2); k4 = F(ts[i] + h, yr[i] + h * k3)
        yr[i + 1] = yr[i] + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
    return ts, ye, yr


def fun_input2(label, default, key):
    s = st.text_input(label, default, key=key)
    try:
        return make_func2(s)
    except ValueError as exc:
        st.error(str(exc)); return None, None
