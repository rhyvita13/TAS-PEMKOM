import numpy as np, sympy as sp, streamlit as st
from helpers import *


def python_code():
    header("Python Code", "Bab 1")
    st.write("Ketik fungsi, lalu lihat ekspresi simbolik, turunan, antiturunan, dan kode lambdify.")
    expr, f = fun_input("f(x) =", "sin(x)/x", "pc_f")
    if expr is None:
        return
    st.latex("f(x) = " + sp.latex(expr))
    try:
        st.latex("f'(x) = " + sp.latex(sp.simplify(sp.diff(expr, x))))
        F = sp.integrate(expr, x)
        st.latex(r"\int f\,dx = " + sp.latex(F))
    except Exception as exc:
        st.error(f"Perhitungan simbolik gagal: {exc}")
    st.code(f"import numpy as np, sympy as sp\nx = sp.symbols('x')\nexpr = {str(expr)!r}\n"
            "f = sp.lambdify(x, sp.sympify(expr), 'numpy')", language="python")
    lo_hi = num_pair("Selang", -10, 10, "pc")
    if lo_hi:
        xs = np.linspace(*lo_hi, 800)
        fig, ax = fig_ax()
        ax.plot(xs, f(xs))
        ax.set_xlabel("x"); ax.set_ylabel("f(x)")
        show(fig)


def function_explorer():
    header("Function Explorer", "Bab 2, 3, 28",
           "Domain, grafik, invers (jika ada), dan komposisi dua fungsi.")
    expr, f = fun_input("f(x) =", "x**2", "fe_f")
    gexpr, g = fun_input("g(x) =", "sin(x)", "fe_g")
    rng = num_pair("Selang x", -5, 5, "fe")
    if expr is None or gexpr is None or rng is None:
        return
    try:
        dom = sp.calculus.util.continuous_domain(expr, x, sp.S.Reals)
        st.latex(r"D_f = " + sp.latex(dom))
    except Exception:
        st.info("Domain tidak dapat ditentukan otomatis.")
    xs = np.linspace(*rng, 800)
    c1, c2 = st.columns(2)
    with c1:
        fig, ax = fig_ax(5, 3.5)
        ax.plot(xs, f(xs), label="f"); ax.plot(xs, g(xs), label="g"); ax.legend()
        ax.set_ylim(-10, 10); ax.set_title("f dan g")
        show(fig)
    with c2:
        comp = expr.subs(x, gexpr)
        st.latex(r"(f\circ g)(x) = " + sp.latex(sp.simplify(comp)))
        fig, ax = fig_ax(5, 3.5)
        ax.plot(xs, f(g(xs)), label="f(g(x))"); ax.plot(xs, g(f(xs)), label="g(f(x))")
        ax.legend(); ax.set_ylim(-10, 10); ax.set_title("Komposisi")
        show(fig)
    try:
        yv = sp.symbols("yv")
        sol = sp.solve(sp.Eq(yv, expr), x)
        if sol:
            st.write("Invers (kandidat, bergantung pada cabang):")
            for s in sol[:3]:
                st.latex(r"f^{-1}(y) = " + sp.latex(s))
        else:
            st.info("Invers simbolik tidak ditemukan.")
    except Exception:
        st.info("Invers simbolik tidak ditemukan.")


def parameter_exploration():
    header("Parameter Exploration", "Bab 3, 4, 11, 27",
           "Geser parameter a, b, c, d pada y = a*f(b(x - c)) + d.")
    base = st.selectbox("Fungsi dasar", ["x**2", "sin(x)", "exp(x)", "abs(x)", "1/x", "sqrt(x)"])
    a = st.slider("a (skala vertikal)", -5.0, 5.0, 1.0, .1)
    b = st.slider("b (skala horizontal)", -5.0, 5.0, 1.0, .1)
    c = st.slider("c (geser horizontal)", -5.0, 5.0, 0.0, .1)
    d = st.slider("d (geser vertikal)", -5.0, 5.0, 0.0, .1)
    rot = st.slider("Rotasi kurva (derajat)", -180, 180, 0)
    expr, f = make_func(base)
    xs = np.linspace(-8, 8, 1200)
    ys = a * f(b * (xs - c)) + d
    th = np.deg2rad(rot)
    xr = xs * np.cos(th) - ys * np.sin(th); yr = xs * np.sin(th) + ys * np.cos(th)
    fig, ax = fig_ax()
    ax.plot(xs, f(xs), "--", color="gray", label="dasar")
    ax.plot(xr, yr, label="hasil"); ax.set_xlim(-8, 8); ax.set_ylim(-8, 8); ax.legend()
    show(fig)
    st.latex(rf"y = {a:g}\,f({b:g}(x-{c:g})) + {d:g}")
