import numpy as np, sympy as sp, streamlit as st
from scipy import integrate
from helpers import *


def root_finder():
    header("Root Finder", "Bab 5, 10", "Bisection, Newton, dan secant dengan tabel iterasi.")
    expr, f = fun_input("f(x) =", "x**3 - x - 2", "rf_f")
    rng = num_pair("Selang", 1, 2, "rf")
    method = st.selectbox("Metode", ["Bisection", "Newton", "Secant"])
    tol = st.number_input("Toleransi", value=1e-8, format="%.1e", min_value=1e-15)
    if expr is None or rng is None:
        return
    a, b = rng
    fv = lambda v: float(f(np.array([v]))[0])
    rows = []
    try:
        if method == "Bisection":
            if fv(a) * fv(b) > 0:
                st.error("f(a) dan f(b) harus berlawanan tanda."); return
            for i in range(100):
                c = (a + b) / 2; rows.append({"i": i, "x": c, "f(x)": fv(c), "lebar": b - a})
                if abs(b - a) < tol: break
                if fv(a) * fv(c) <= 0: b = c
                else: a = c
        elif method == "Newton":
            fp = sp.lambdify(x, sp.diff(expr, x), "numpy"); c = (a + b) / 2
            for i in range(100):
                d = float(fp(c))
                if d == 0: st.error("Turunan nol, Newton berhenti."); break
                cn = c - fv(c) / d; rows.append({"i": i, "x": cn, "f(x)": fv(cn), "lebar": abs(cn - c)})
                if abs(cn - c) < tol: break
                c = cn
        else:
            for i in range(100):
                den = fv(b) - fv(a)
                if den == 0: st.error("Pembagi nol pada secant."); break
                c = b - fv(b) * (b - a) / den; rows.append({"i": i, "x": c, "f(x)": fv(c), "lebar": abs(c - b)})
                a, b = b, c
                if abs(b - a) < tol: break
    except (ValueError, OverflowError) as exc:
        st.error(f"Iterasi gagal: {exc}"); return
    if rows:
        st.dataframe(rows); st.success(f"Akar hampiran: {rows[-1]['x']:.12f}")
        st.line_chart({"log10 lebar": np.log10(np.maximum([r["lebar"] for r in rows], 1e-17))})


def finite_difference():
    header("Galat Beda Hingga", "Bab 6", "Beda maju, mundur, dan pusat terhadap turunan eksak.")
    expr, f = fun_input("f(x) =", "sin(x)", "fd_f")
    x0 = st.number_input("x0", value=1.0)
    if expr is None:
        return
    ex = float(sp.diff(expr, x).subs(x, x0))
    h = 10.0 ** -np.arange(1, 16, dtype=float)
    F = lambda v: f(np.asarray(v, dtype=float))
    fw = (F(x0 + h) - F(x0)) / h; bw = (F(x0) - F(x0 - h)) / h; ce = (F(x0 + h) - F(x0 - h)) / (2 * h)
    fig, ax = fig_ax(); 
    for d, n in ((fw, "maju"), (bw, "mundur"), (ce, "pusat")):
        ax.loglog(h, np.abs(d - ex) + 1e-18, "o-", label=n)
    ax.set_xlabel("h"); ax.set_ylabel("galat"); ax.legend(); show(fig)
    st.dataframe({"h": h, "galat maju": abs(fw - ex), "galat pusat": abs(ce - ex)})


def integration_lab():
    header("Integration Lab", "Bab 16, 15.3", "Galat aturan kiri, tengah, trapesium, Simpson, dan quad.")
    expr, f = fun_input("f(x) =", "exp(-x**2)", "il_f")
    rng = num_pair("Selang", 0, 1, "il")
    if expr is None or rng is None:
        return
    a, b = rng
    ref = integrate.quad(lambda s: float(f(np.array([s]))[0]), a, b, epsabs=1e-13)[0]
    ns = np.array([2, 4, 8, 16, 32, 64, 128, 256, 512])
    res = {"kiri": [], "tengah": [], "trapesium": [], "Simpson": []}
    for n in ns:
        xs = np.linspace(a, b, n + 1); h = (b - a) / n
        res["kiri"].append(h * f(xs[:-1]).sum())
        res["tengah"].append(h * f((xs[:-1] + xs[1:]) / 2).sum())
        res["trapesium"].append(integrate.trapezoid(f(xs), xs))
        res["Simpson"].append(integrate.simpson(f(xs), x=xs))
    fig, ax = fig_ax()
    for k, v in res.items():
        ax.loglog(ns, np.abs(np.array(v) - ref) + 1e-17, "o-", label=k)
    ax.set_xlabel("n"); ax.set_ylabel("galat"); ax.legend(); show(fig)
    st.write(f"Nilai referensi (quad): {ref:.14f}")
    st.dataframe({"n": ns, **{k: np.abs(np.array(v) - ref) for k, v in res.items()}})


def euler_vs_rk4():
    header("Euler vs RK4", "Bab 25", "Orde konvergensi pada y' = -y, y(0)=1.")
    ns = np.array([5, 10, 20, 40, 80, 160, 320])
    T = st.number_input("T", value=2.0, min_value=0.1)
    ee, er = [], []
    for n in ns:
        _, ye, yr = euler_rk4(lambda a, b: -b, 1.0, T, int(n))
        ee.append(abs(ye[-1] - np.exp(-T))); er.append(abs(yr[-1] - np.exp(-T)) + 1e-18)
    fig, ax = fig_ax(); ax.loglog(T / ns, ee, "o-", label="Euler"); ax.loglog(T / ns, er, "s-", label="RK4")
    ax.set_xlabel("h"); ax.set_ylabel("galat"); ax.legend(); show(fig)
    st.write(f"Kemiringan Euler ~ {np.polyfit(np.log(T/ns), np.log(ee), 1)[0]:.2f}, RK4 ~ {np.polyfit(np.log(T/ns), np.log(er), 1)[0]:.2f}")
