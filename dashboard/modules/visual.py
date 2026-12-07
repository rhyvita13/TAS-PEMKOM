import numpy as np, sympy as sp, streamlit as st
from helpers import *


def batik():
    header("Mathematical Batik Generator", "Bab 15.1, 20", "Motif dari kurva mawar polar berlapis.")
    k = st.slider("Simetri k", 2, 12, 5); amp = st.slider("Amplitudo", .2, 2.0, 1.0, .1)
    layers = st.slider("Lapisan", 1, 8, 4)
    cmap = st.selectbox("Palet", ["copper", "viridis", "plasma", "cividis", "magma"])
    import matplotlib.pyplot as plt
    th = np.linspace(0, 2 * np.pi, 1500)
    fig, ax = plt.subplots(figsize=(5, 5)); col = plt.get_cmap(cmap)
    for i in range(1, layers + 1):
        r = amp * i / layers * np.cos(k * th + i)
        ax.plot(r * np.cos(th), r * np.sin(th), color=col(i / layers), lw=1.2)
    ax.set_aspect("equal"); ax.axis("off"); show(fig)


def polar_parametric():
    header("Polar & Parametrik", "Bab 20, 24")
    mode = st.radio("Mode", ["Polar r(t)", "Parametrik x(t), y(t)"], horizontal=True)
    T = st.slider("Rentang t (x pi)", 1, 12, 2)
    ts = np.linspace(0, T * np.pi, 2000)
    try:
        if mode.startswith("Polar"):
            e, rf = make_func(st.text_input("r(x) dengan x sebagai sudut", "1 + 2*cos(3*x)", key="pp_r"))
            r = rf(ts); X, Y = r * np.cos(ts), r * np.sin(ts)
        else:
            _, fx = make_func(st.text_input("x(x) =", "sin(3*x)", key="pp_x"))
            _, fy = make_func(st.text_input("y(x) =", "sin(2*x)", key="pp_y"))
            X, Y = fx(ts), fy(ts)
    except ValueError as exc:
        st.error(str(exc)); return
    fig, ax = fig_ax(5, 5); ax.plot(X, Y); ax.set_aspect("equal"); show(fig)


def solid_revolution():
    header("Solid of Revolution (3D)", "Bab 15.2", "Benda putar mengelilingi sumbu x.")
    expr, f = fun_input("r(x) =", "sqrt(x)", "sr_f")
    rng = num_pair("Selang", 0, 4, "sr")
    if expr is None or rng is None:
        return
    import plotly.graph_objects as go
    xs = np.linspace(*rng, 80); r = np.abs(f(xs)); ph = np.linspace(0, 2 * np.pi, 60)
    if not np.all(np.isfinite(r)):
        st.error("Fungsi tidak terdefinisi pada seluruh selang."); return
    X, P = np.meshgrid(xs, ph)
    R = np.tile(r, (len(ph), 1))
    st.plotly_chart(go.Figure(go.Surface(x=X, y=R * np.cos(P), z=R * np.sin(P), showscale=False)), width="stretch")
    st.metric("Volume (cakram)", f"{np.pi*float(__import__('scipy.integrate',fromlist=['x']).trapezoid(r**2, xs)):.5f}")


def surface_plane():
    header("Surface & Tangent Plane", "Bab 21")
    expr, f = fun_input2("f(x,y) =", "sin(x)*cos(y)", "sp_f")
    if expr is None:
        return
    import plotly.graph_objects as go
    a = st.slider("x0", -2.0, 2.0, .5, .1); b = st.slider("y0", -2.0, 2.0, .5, .1)
    fx, fy = sp.diff(expr, x), sp.diff(expr, y); sub = {x: a, y: b}
    try:
        z0 = float(expr.subs(sub)); mx = float(fx.subs(sub)); my = float(fy.subs(sub))
    except (TypeError, ValueError):
        st.error("Fungsi tidak terdefinisi di titik itu."); return
    X, Y = np.meshgrid(np.linspace(-3, 3, 60), np.linspace(-3, 3, 60))
    fig = go.Figure([go.Surface(x=X, y=Y, z=f(X, Y), opacity=.8, showscale=False),
                     go.Surface(x=X, y=Y, z=z0 + mx * (X - a) + my * (Y - b), opacity=.4, showscale=False)])
    st.plotly_chart(fig, width="stretch")


def vector_field():
    header("Vector Field Explorer", "Bab 24")
    try:
        P = make_func2(st.text_input("P(x,y) =", "-y", key="vf_p"))
        Q = make_func2(st.text_input("Q(x,y) =", "x", key="vf_q"))
    except ValueError as exc:
        st.error(str(exc)); return
    div = sp.diff(P[0], x) + sp.diff(Q[0], y); curl = sp.diff(Q[0], x) - sp.diff(P[0], y)
    st.latex(r"\nabla\cdot F = " + sp.latex(div) + r",\quad \mathrm{curl}\,F = " + sp.latex(curl))
    X, Y = np.meshgrid(np.linspace(-3, 3, 20), np.linspace(-3, 3, 20))
    fig, ax = fig_ax(); ax.quiver(X, Y, P[1](X, Y), Q[1](X, Y)); show(fig)
