import numpy as np, sympy as sp, streamlit as st
from scipy import integrate, optimize
from scipy.integrate import trapezoid
from helpers import *


def limit_explorer():
    header("Limit Explorer", "Bab 4", "Hampiri limit dari kiri dan kanan.")
    expr, f = fun_input("f(x) =", "sin(x)/x", "lim_f")
    a = st.number_input("Titik a", value=0.0)
    if expr is None:
        return
    try:
        L = sp.limit(expr, x, a)
        Ll = sp.limit(expr, x, a, "-"); Lr = sp.limit(expr, x, a, "+")
        st.latex(rf"\lim_{{x\to {a:g}}} f = {sp.latex(L)}\quad (L^-={sp.latex(Ll)},\ L^+={sp.latex(Lr)})")
    except Exception as exc:
        st.error(f"Limit simbolik gagal: {exc}")
    k = np.arange(1, 9)
    h = 10.0 ** -k
    st.dataframe({"h": h, "f(a-h)": f(a - h), "f(a+h)": f(a + h)})
    xs = np.linspace(a - 3, a + 3, 1000)
    fig, ax = fig_ax()
    ax.plot(xs, f(xs)); ax.axvline(a, color="r", ls="--")
    ys = f(xs); fin = ys[np.isfinite(ys)]
    if fin.size:
        ax.set_ylim(np.percentile(fin, 2) - 1, np.percentile(fin, 98) + 1)
    show(fig)


def tangent_simulator():
    header("Tangent Line Simulator", "Bab 6", "Garis singgung dan garis sekan.")
    expr, f = fun_input("f(x) =", "x**3 - 2*x", "tl_f")
    x0 = st.slider("x0", -3.0, 3.0, 1.0, .05)
    h = st.slider("h (sekan)", 0.01, 2.0, 0.5, .01)
    if expr is None:
        return
    d = sp.diff(expr, x)
    fp = sp.lambdify(x, d, "numpy")
    try:
        m = float(fp(x0)); y0 = float(f(np.array([x0]))[0])
    except Exception as exc:
        st.error(f"Tidak dapat dihitung di x0: {exc}"); return
    xs = np.linspace(-4, 4, 800)
    fig, ax = fig_ax()
    ax.plot(xs, f(xs), label="f")
    ax.plot(xs, y0 + m * (xs - x0), label=f"singgung m={m:.3f}")
    y1 = float(f(np.array([x0 + h]))[0]); ms = (y1 - y0) / h
    ax.plot(xs, y0 + ms * (xs - x0), "--", label=f"sekan m={ms:.3f}")
    ax.plot([x0], [y0], "ro"); ax.legend(); ax.set_ylim(-10, 10)
    show(fig)
    st.latex("f'(x) = " + sp.latex(d))


def function_optimizer():
    header("Function Optimizer", "Bab 9", "Titik kritis, jenis, dan titik belok.")
    expr, f = fun_input("f(x) =", "x**3 - 3*x", "op_f")
    rng = num_pair("Selang", -3, 3, "op")
    if expr is None or rng is None:
        return
    try:
        d1 = sp.diff(expr, x); d2 = sp.diff(expr, x, 2)
        crit = [c for c in sp.solve(d1, x) if c.is_real]
        rows = []
        for c in crit:
            v = d2.subs(x, c)
            jenis = "minimum lokal" if v > 0 else "maksimum lokal" if v < 0 else "uji gagal (f''=0)"
            rows.append({"x": float(c), "f(x)": float(expr.subs(x, c)), "jenis": jenis})
        infl = [c for c in sp.solve(d2, x) if c.is_real]
    except Exception as exc:
        st.error(f"Gagal menganalisis: {exc}"); return
    st.latex("f' = " + sp.latex(d1) + r",\quad f'' = " + sp.latex(d2))
    if rows:
        st.dataframe(rows)
    else:
        st.info("Tidak ada titik kritis nyata.")
    xs = np.linspace(*rng, 800)
    fig, ax = fig_ax(); ax.plot(xs, f(xs))
    for r in rows:
        ax.plot(r["x"], r["f(x)"], "ro")
    for c in infl:
        ax.plot(float(c), float(expr.subs(x, c)), "gs")
    show(fig)


def ftc_explorer():
    header("FTC Explorer", "Bab 13", "Fungsi akumulasi A(x) = integral f dari a sampai x.")
    expr, f = fun_input("f(t) =", "cos(t)", "ftc_f", var=t)
    a = st.number_input("Titik awal a", value=0.0)
    xv = st.slider("x", -6.0, 6.0, 2.0, .05)
    if expr is None:
        return
    ts = np.linspace(min(a, xv), max(a, xv), 400)
    A = integrate.quad(lambda s: float(f(np.array([s]))[0]), a, xv)[0]
    xs = np.linspace(-6, 6, 800)
    fig, ax = fig_ax(); ax.plot(xs, f(xs))
    ax.fill_between(ts, f(ts), alpha=.3)
    ax.plot([xv], [f(np.array([xv]))[0]], "ro"); ax.set_ylim(-5, 5)
    show(fig)
    st.metric("A(x) numerik", f"{A:.6f}")
    st.write(f"f(x) = {float(f(np.array([xv]))[0]):.6f} sama dengan A'(x) menurut Teorema Dasar Kalkulus.")


def riemann_simulator():
    header("Riemann Simulator", "Bab 12", "Bandingkan jumlah Riemann dengan nilai integral.")
    expr, f = fun_input("f(x) =", "x**2", "rm_f")
    rng = num_pair("Selang", 0, 2, "rm")
    n = st.slider("n (subinterval)", 1, 500, 10)
    rule = st.selectbox("Aturan", ["kiri", "kanan", "tengah", "trapesium", "Simpson"])
    if expr is None or rng is None:
        return
    a, b = rng
    xs = np.linspace(a, b, n + 1); h = (b - a) / n
    if rule == "kiri": S = h * f(xs[:-1]).sum()
    elif rule == "kanan": S = h * f(xs[1:]).sum()
    elif rule == "tengah": S = h * f((xs[:-1] + xs[1:]) / 2).sum()
    elif rule == "trapesium": S = h * (f(xs).sum() - (f(xs[0:1])[0] + f(xs[-1:])[0]) / 2)
    else:
        m = n + (n % 2); xx = np.linspace(a, b, m + 1)
        S = (b - a) / m / 3 * (f(xx[:1])[0] + f(xx[-1:])[0] + 4 * f(xx[1:-1:2]).sum() + 2 * f(xx[2:-1:2]).sum())
    ex = integrate.quad(lambda s: float(f(np.array([s]))[0]), a, b)[0]
    c1, c2, c3 = st.columns(3)
    c1.metric("Hampiran", f"{S:.8f}"); c2.metric("Eksak (quad)", f"{ex:.8f}"); c3.metric("Galat", f"{abs(S-ex):.2e}")
    gx = np.linspace(a, b, 600)
    fig, ax = fig_ax(); ax.plot(gx, f(gx), "k")
    if rule in ("kiri", "kanan", "tengah") and n <= 100:
        pts = {"kiri": xs[:-1], "kanan": xs[1:], "tengah": (xs[:-1] + xs[1:]) / 2}[rule]
        ax.bar(xs[:-1], f(pts), width=h, align="edge", alpha=.4, edgecolor="b")
    show(fig)


def area_between():
    header("Area Between Curves", "Bab 15.1", "Luas daerah antara dua kurva.")
    e1, f1 = fun_input("f(x) =", "x", "ab_f")
    e2, f2 = fun_input("g(x) =", "x**2", "ab_g")
    if e1 is None or e2 is None:
        return
    try:
        pts = sorted(float(s) for s in sp.solve(sp.Eq(e1, e2), x) if s.is_real)
    except Exception:
        pts = []
    st.write("Titik potong:", [round(p, 6) for p in pts] or "tidak ditemukan")
    rng = (pts[0], pts[-1]) if len(pts) >= 2 else (0.0, 1.0)
    a = st.number_input("Batas bawah", value=float(rng[0])); b = st.number_input("Batas atas", value=float(rng[1]))
    if a >= b:
        st.error("Batas bawah harus kurang dari batas atas."); return
    xs = np.linspace(a, b, 600)
    L = trapezoid(np.abs(f1(xs) - f2(xs)), xs); S = trapezoid(f1(xs) - f2(xs), xs)
    st.metric("Luas sebenarnya", f"{L:.6f}"); st.metric("Luas bertanda", f"{S:.6f}")
    fig, ax = fig_ax(); ax.plot(xs, f1(xs)); ax.plot(xs, f2(xs))
    ax.fill_between(xs, f1(xs), f2(xs), alpha=.3)
    show(fig)


def arc_length():
    header("Arc Length Lab", "Bab 15.3", "Poligon berruas n menghampiri panjang busur.")
    expr, f = fun_input("f(x) =", "x**2", "al_f")
    rng = num_pair("Selang", 0, 2, "al")
    n = st.slider("Banyak ruas n", 1, 200, 5)
    if expr is None or rng is None:
        return
    a, b = rng
    xs = np.linspace(a, b, n + 1); ys = f(xs)
    poly = float(np.sum(np.hypot(np.diff(xs), np.diff(ys))))
    fp = sp.lambdify(x, sp.diff(expr, x), "numpy")
    try:
        exact = integrate.quad(lambda s: float(np.sqrt(1 + np.asarray(fp(s), dtype=float) ** 2)), a, b)[0]
    except Exception as exc:
        st.error(f"Integral gagal: {exc}"); return
    st.metric("Panjang poligon", f"{poly:.6f}"); st.metric("Panjang integral", f"{exact:.6f}")
    st.metric("Galat", f"{abs(exact-poly):.2e}")
    gx = np.linspace(a, b, 500)
    fig, ax = fig_ax(); ax.plot(gx, f(gx)); ax.plot(xs, ys, "o-r", ms=3)
    show(fig)


def taylor_page():
    header("Taylor Series Approximation", "Bab 19", "Polinom Taylor derajat n di sekitar x0.")
    expr, f = fun_input("f(x) =", "exp(x)", "ty_f")
    x0 = st.number_input("Pusat x0", value=0.0)
    n = st.slider("Derajat n", 0, 15, 4)
    if expr is None:
        return
    try:
        P = sp.series(expr, x, x0, n + 1).removeO()
    except Exception as exc:
        st.error(f"Deret gagal: {exc}"); return
    st.latex("P_n(x) = " + sp.latex(P))
    Pf = sp.lambdify(x, P, "numpy")
    xs = np.linspace(x0 - 4, x0 + 4, 800)
    py = np.broadcast_to(np.asarray(Pf(xs), dtype=float), xs.shape)
    fig, ax = fig_ax(); ax.plot(xs, f(xs), label="f"); ax.plot(xs, py, label=f"P{n}")
    ys = f(xs); fin = ys[np.isfinite(ys)]
    if fin.size:
        ax.set_ylim(fin.min() - 1, min(fin.max(), 50) + 1)
    ax.legend(); show(fig)


def series_explorer():
    header("Sequence & Series Explorer", "Bab 18", "Suku dan jumlah parsial.")
    expr = st.text_input("a_n (variabel t sebagai n) =", "1/t**2", key="se_a")
    N = st.slider("N", 5, 500, 50)
    try:
        e = parse_expr_safe(expr)
        if e.free_symbols - {t}:
            raise ValueError("Gunakan hanya variabel t sebagai n.")
        fn = sp.lambdify(t, e, "numpy")
        n = np.arange(1, N + 1, dtype=float)
        a = np.broadcast_to(np.asarray(fn(n), dtype=float), n.shape)
    except ValueError as exc:
        st.error(str(exc)); return
    S = np.cumsum(a)
    c1, c2 = st.columns(2)
    fig, ax = fig_ax(5, 3.5); ax.plot(n, a, "o-", ms=3); ax.set_title("a_n"); c1.pyplot(fig)
    fig2, ax2 = fig_ax(5, 3.5); ax2.plot(n, S, "o-", ms=3); ax2.set_title("S_N"); c2.pyplot(fig2)
    import matplotlib.pyplot as plt; plt.close(fig); plt.close(fig2)
    st.metric(f"S_{N}", f"{S[-1]:.8f}")


def partial_gradient():
    header("Partial Derivative & Gradient Explorer", "Bab 21, 22")
    expr, f = fun_input2("f(x,y) =", "x**2 + x*y + y**2", "pg_f")
    if expr is None:
        return
    px, py_ = st.slider("x0", -3.0, 3.0, 1.0, .1), st.slider("y0", -3.0, 3.0, 1.0, .1)
    gx, gy = sp.diff(expr, x), sp.diff(expr, y)
    st.latex(r"f_x = " + sp.latex(gx) + r",\quad f_y = " + sp.latex(gy))
    G = np.array([float(gx.subs({x: px, y: py_})), float(gy.subs({x: px, y: py_}))])
    st.write(f"Gradien di titik: ({G[0]:.4f}, {G[1]:.4f}), norma = {np.linalg.norm(G):.4f}")
    X, Y = np.meshgrid(np.linspace(-3, 3, 100), np.linspace(-3, 3, 100))
    fig, ax = fig_ax(); cs = ax.contour(X, Y, f(X, Y), 20); ax.clabel(cs, fontsize=6)
    ax.quiver([px], [py_], [G[0]], [G[1]], color="r", angles="xy")
    ax.plot([px], [py_], "ro"); show(fig)




def double_integral():
    header("Double Integral Lab", "Bab 23", "Integral lipat dua pada persegi panjang; kisi vs Monte Carlo.")
    expr, f = fun_input2("f(x,y) =", "x*y + 1", "di_f")
    xr = num_pair("x", 0, 1, "dix"); yr = num_pair("y", 0, 2, "diy")
    n = st.slider("Sampel Monte Carlo", 100, 100000, 5000, 100)
    if expr is None or xr is None or yr is None:
        return
    try:
        ex = float(sp.integrate(sp.integrate(expr, (y, *yr)), (x, *xr)))
    except Exception:
        ex = float("nan")
    rng = np.random.default_rng(0)
    px = rng.uniform(*xr, n); py_ = rng.uniform(*yr, n)
    A = (xr[1] - xr[0]) * (yr[1] - yr[0])
    mc = A * f(px, py_).mean()
    g = 100; gx = np.linspace(*xr, g); gy = np.linspace(*yr, g)
    X, Y = np.meshgrid(gx, gy); grid = trapezoid(trapezoid(f(X, Y), gx, axis=1), gy)
    st.dataframe({"Metode": ["Simbolik", "Trapesium 100x100", "Monte Carlo"], "Nilai": [ex, grid, mc]})


def ode_solver():
    header("ODE Solver", "Bab 25", "Euler, RK4, dan solusi referensi untuk y' = f(t, y).")
    s = st.text_input("y' = f(t, y)", "-2*y + t", key="ode_f")
    y0 = st.number_input("y(0)", value=1.0); T = st.number_input("T akhir", value=5.0, min_value=0.1)
    n = st.slider("Langkah n", 5, 500, 20)
    try:
        e = parse_expr_safe(s)
        if e.free_symbols - {t, y}:
            raise ValueError("Hanya variabel t dan y.")
        F = sp.lambdify((t, y), e, "numpy")
    except ValueError as exc:
        st.error(str(exc)); return
    from helpers import euler_rk4
    ts, ye, yr = euler_rk4(F, y0, T, n)
    ref = integrate.solve_ivp(lambda a, b: F(a, b[0]), (0, T), [y0], dense_output=True, rtol=1e-10, atol=1e-12)
    fig, ax = fig_ax(); tt = np.linspace(0, T, 400)
    ax.plot(tt, ref.sol(tt)[0], "k", label="referensi"); ax.plot(ts, ye, "o--", ms=3, label="Euler")
    ax.plot(ts, yr, "s--", ms=3, label="RK4"); ax.legend(); show(fig)
    st.write(f"Galat akhir: Euler {abs(ye[-1]-ref.sol(T)[0]):.2e}, RK4 {abs(yr[-1]-ref.sol(T)[0]):.2e}")
