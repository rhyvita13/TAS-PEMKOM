import numpy as np, sympy as sp, streamlit as st
from scipy import integrate, stats
from helpers import *


def motion_simulator():
    header("Motion Simulator", "Bab 8", "Posisi, kecepatan, percepatan, jerk, dan titik berbalik.")
    expr, f = fun_input("s(t) dalam x (x sebagai waktu) =", "x**3 - 6*x**2 + 9*x", "ms_f")
    rng = num_pair("Waktu", 0, 5, "ms")
    if expr is None or rng is None:
        return
    v = sp.diff(expr, x); a = sp.diff(expr, x, 2); j = sp.diff(expr, x, 3)
    st.latex("v = " + sp.latex(v) + ",\\ a = " + sp.latex(a) + ",\\ j = " + sp.latex(j))
    try:
        turn = [float(r) for r in sp.solve(v, x) if r.is_real and rng[0] <= float(r) <= rng[1]]
    except Exception:
        turn = []
    st.write("Titik berbalik (v=0):", [round(r, 5) for r in turn] or "tidak ada")
    ts = np.linspace(*rng, 600)
    fig, axs = __import__("matplotlib.pyplot").pyplot.subplots(3, 1, figsize=(7, 7), sharex=True)
    for ax, e, n in zip(axs, (expr, v, a), ("posisi", "kecepatan", "percepatan")):
        g = sp.lambdify(x, e, "numpy"); ax.plot(ts, np.broadcast_to(g(ts), ts.shape)); ax.set_ylabel(n); ax.grid(alpha=.3)
    show(fig)


def projectile():
    header("Proyektil", "Bab 26, 29", "Lintasan dengan atau tanpa hambatan udara linear.")
    v0 = st.slider("v0 (m/s)", 1.0, 100.0, 30.0); ang = st.slider("Sudut (derajat)", 5, 85, 45)
    drag = st.checkbox("Hambatan udara"); k = st.slider("Koefisien k", 0.0, 1.0, 0.1, .01) if drag else 0.0
    g = 9.81; th = np.deg2rad(ang)
    def rhs(_, s): return [s[2], s[3], -k * s[2], -g - k * s[3]]
    ev = lambda _, s: s[1]; ev.terminal = True; ev.direction = -1
    sol = integrate.solve_ivp(rhs, (0, 60), [0, 0, v0 * np.cos(th), v0 * np.sin(th)], events=ev, max_step=.02)
    fig, ax = fig_ax(); ax.plot(sol.y[0], sol.y[1]); ax.set_xlabel("x (m)"); ax.set_ylabel("y (m)"); show(fig)
    st.metric("Jangkauan", f"{sol.y[0][-1]:.2f} m"); st.metric("Tinggi maks", f"{sol.y[1].max():.2f} m")


def gradient_descent_lab():
    header("Gradient Descent Lab", "Bab 11, 22, 28", "Penurunan gradien pada f(x,y).")
    expr, f = fun_input2("f(x,y) =", "x**2 + 3*y**2", "gd_f")
    if expr is None:
        return
    lr = st.slider("Laju belajar", 0.001, 1.0, 0.1, .001); it = st.slider("Iterasi", 1, 300, 50)
    x0 = st.number_input("x0", value=3.0); y0 = st.number_input("y0", value=2.0)
    gf = sp.lambdify((x, y), [sp.diff(expr, x), sp.diff(expr, y)], "numpy")
    p = np.array([x0, y0], float); path = [p.copy()]
    for _ in range(it):
        p = p - lr * np.array(gf(*p), dtype=float); path.append(p.copy())
        if not np.all(np.isfinite(p)) or np.abs(p).max() > 1e8:
            st.error("Divergen: kecilkan laju belajar."); break
    P = np.array(path)
    ext = max(4.0, np.nanmax(np.abs(P[np.abs(P).max(1) < 1e3])) * 1.1) if len(P) else 4
    X, Y = np.meshgrid(np.linspace(-ext, ext, 120), np.linspace(-ext, ext, 120))
    fig, ax = fig_ax(); ax.contour(X, Y, f(X, Y), 25); ax.plot(P[:, 0], P[:, 1], "r.-", ms=3); show(fig)
    st.write(f"Titik akhir: ({P[-1,0]:.5f}, {P[-1,1]:.5f})")


def probability_lab():
    header("Probability Lab", "Bab 17", "Peluang sebagai integral kerapatan dan Monte Carlo.")
    mu = st.slider("mu", -3.0, 3.0, 0.0, .1); sg = st.slider("sigma", .2, 3.0, 1.0, .1)
    rng = num_pair("Batas peluang", -1, 1, "pl")
    n = st.slider("Sampel", 100, 100000, 5000, 100)
    if rng is None:
        return
    a, b = rng; d = stats.norm(mu, sg)
    xs = np.linspace(mu - 4 * sg, mu + 4 * sg, 500); m = (xs >= a) & (xs <= b)
    S = d.rvs(n, random_state=1); mc = np.mean((S >= a) & (S <= b))
    c1, c2 = st.columns(2)
    fig, ax = fig_ax(5, 3.5); ax.plot(xs, d.pdf(xs)); ax.fill_between(xs[m], d.pdf(xs[m]), alpha=.4); c1.pyplot(fig)
    fig2, ax2 = fig_ax(5, 3.5); ax2.hist(S, 40, density=True, alpha=.6); ax2.plot(xs, d.pdf(xs)); c2.pyplot(fig2)
    import matplotlib.pyplot as plt; plt.close(fig); plt.close(fig2)
    st.write(f"P(a<=X<=b) integral = {d.cdf(b)-d.cdf(a):.5f}; Monte Carlo = {mc:.5f}")


def population_sir():
    header("Population, Logistic & SIR", "Bab 25, 29")
    model = st.radio("Model", ["Logistik", "SIR"], horizontal=True)
    if model == "Logistik":
        r = st.slider("r", .05, 2.0, .5); K = st.number_input("K", value=100.0, min_value=1.0)
        P0 = st.number_input("P0", value=5.0, min_value=0.0); T = st.slider("T", 5, 60, 20)
        tt = np.linspace(0, T, 300)
        if P0 == 0: P = np.zeros_like(tt)
        else: P = K / (1 + (K - P0) / P0 * np.exp(-r * tt))
        fig, ax = fig_ax(); ax.plot(tt, P); ax.axhline(K, ls="--", color="gray"); show(fig)
    else:
        beta = st.slider("beta", .05, 2.0, .5); gam = st.slider("gamma", .01, 1.0, .1)
        I0 = st.slider("I0", .001, .2, .01); T = st.slider("T", 20, 300, 100)
        s = integrate.solve_ivp(lambda _, u: [-beta * u[0] * u[1], beta * u[0] * u[1] - gam * u[1], gam * u[1]],
                                (0, T), [1 - I0, I0, 0], dense_output=True)
        tt = np.linspace(0, T, 400); U = s.sol(tt)
        fig, ax = fig_ax()
        for r_, n in zip(U, "SIR"): ax.plot(tt, r_, label=n)
        ax.legend(); show(fig); st.write(f"R0 = {beta/gam:.2f}")


